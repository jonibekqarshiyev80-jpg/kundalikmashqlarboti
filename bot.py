import asyncio
import logging
import os
from typing import Any

from aiogram import Bot, Dispatcher, F
from aiogram.exceptions import TelegramNetworkError
from aiogram.filters import Command
from aiogram.types import Message
from aiohttp import web
from dotenv import load_dotenv

from ai_agent import MAX_HISTORY_MESSAGES, OpenRouterError, ask_openrouter
from checker import check_solution
from storage import get_user, mark_solved, set_current_task_id
from tasks import TASKS, get_next_unsolved_task_id

load_dotenv()
bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
logger = logging.getLogger(__name__)

# Foydalanuvchi hozir yechim yuborish rejimida ekanini eslab qolamiz
waiting_solution: set[int] = set()
ai_mode_users: set[int] = set()
ai_history: dict[int, list[dict[str, str]]] = {}

AI_SYSTEM_MESSAGE = {
    "role": "system",
    "content": (
        "Siz o‘zbek tilida javob beradigan Python o‘qituvchi yordamchisiz. "
        "Savollarga tushunarli va qisqa javob bering, kerak bo‘lsa misol keltiring. "
        "O‘quvchining kodini tushuntiring va xatolarini topishga yordam bering."
    ),
}


async def answer_with_retry(message: Message, text: str, **kwargs: Any) -> None:
    retries = 3
    for attempt in range(retries):
        try:
            await message.answer(text, **kwargs)
            return
        except TelegramNetworkError as error:
            if attempt == retries - 1:
                logger.error("Telegram javobini yuborib bo‘lmadi: %s", error)
                return

            delay = 2**attempt
            logger.warning(
                "Telegram bilan aloqa uzildi; %s soniyadan keyin qayta uriniladi.",
                delay,
            )
            await asyncio.sleep(delay)


def get_task_by_id(task_id: int | None) -> dict | None:
    for task in TASKS:
        if task["id"] == task_id:
            return task
    return None


async def send_lesson(message: Message, task: dict | None) -> None:
    if task is None:
        waiting_solution.discard(message.from_user.id)
        await answer_with_retry(
            message,
            f"Tabriklayman! Siz barcha {len(TASKS)} ta Python mashqini yechdingiz. "
            "Hozircha yangi mashqlar yo‘q.",
        )
        return

    waiting_solution.add(message.from_user.id)
    await answer_with_retry(
        message,
        f"<b>Dars #{task['id']} — {task['title']}</b> · {task['difficulty']} "
        f"(+{task['xp']} XP)\n\n"
        f"{task['prompt']}\n\n"
        "Yechimingizni kod ko‘rinishida yuboring.",
        parse_mode="HTML",
    )


@dp.message(Command("start"))
async def cmd_start(message: Message) -> None:
    user = get_user(message.from_user.id)
    await answer_with_retry(
        message,
        "Salom! Kundalik Python mashq botiga xush kelibsiz.\n\n"
        "Buyruqlar:\n"
        "/dars — joriy darsni olish\n"
        "/ai — AI yordamchi bilan suhbat\n"
        "/ai_off — AI suhbatni tugatish\n"
        "/profile — XP va yechilgan masalalar\n\n"
        f"Hozirgi XP: <b>{user['xp']}</b>",
        parse_mode="HTML",
    )


@dp.message(Command("profile"))
async def cmd_profile(message: Message) -> None:
    user = get_user(message.from_user.id)
    await answer_with_retry(
        message,
        f"XP: <b>{user['xp']}</b>\n"
        f"Yechilgan vazifalar soni: <b>{len(user['solved'])}/{len(TASKS)}</b>",
        parse_mode="HTML",
    )


@dp.message(Command("dars", "task"))
async def cmd_dars(message: Message) -> None:
    user = get_user(message.from_user.id)
    task = get_task_by_id(user["current_task_id"])
    if task is None or task["id"] in user["solved"]:
        start_id = user["current_task_id"]
        if start_id is None:
            start_id = 0
        elif task is not None:
            start_id += 1
        next_id = get_next_unsolved_task_id(user["solved"], start_id)
        if next_id is not None:
            set_current_task_id(message.from_user.id, next_id)
        task = get_task_by_id(next_id)
    await send_lesson(message, task)


@dp.message(Command("ai"))
async def cmd_ai(message: Message) -> None:
    uid = message.from_user.id
    if not os.getenv("OPENROUTER_API_KEY"):
        await answer_with_retry(
            message,
            "AI yordamchi sozlanmagan. Bot egasi .env fayliga OPENROUTER_API_KEY qiymatini qo‘shishi kerak.",
        )
        return

    ai_mode_users.add(uid)
    ai_history[uid] = []
    await answer_with_retry(
        message,
        "AI yordamchi yoqildi. Python yoki boshqa savolingizni yozing.\n"
        "Suhbatni tugatish uchun /ai_off buyrug‘ini yuboring.",
    )


@dp.message(Command("ai_off"))
async def cmd_ai_off(message: Message) -> None:
    uid = message.from_user.id
    ai_mode_users.discard(uid)
    ai_history.pop(uid, None)
    await answer_with_retry(message, "AI yordamchi o‘chirildi.")


@dp.message(F.text)
async def handle_code(message: Message) -> None:
    uid = message.from_user.id
    if uid in ai_mode_users:
        history = ai_history.setdefault(uid, [])
        history.append({"role": "user", "content": message.text[:4000]})
        try:
            response = await ask_openrouter([AI_SYSTEM_MESSAGE, *history])
        except OpenRouterError as error:
            history.pop()
            logger.warning("OpenRouter so‘rovi bajarilmadi: %s", error)
            await answer_with_retry(message, str(error))
            return

        history.append({"role": "assistant", "content": response})
        ai_history[uid] = history[-MAX_HISTORY_MESSAGES:]
        await answer_with_retry(message, response)
        return

    if uid not in waiting_solution:
        await answer_with_retry(message, "Avval /task buyrug‘i bilan vazifani oling.")
        return

    user = get_user(uid)
    task = get_task_by_id(user["current_task_id"])
    if task is None:
        waiting_solution.discard(uid)
        await answer_with_retry(
            message,
            f"Tabriklayman! Siz barcha {len(TASKS)} ta Python mashqini yechdingiz. "
            "Hozircha yangi mashqlar yo‘q.",
        )
        return

    ok, feedback = check_solution(message.text, task["func_name"], task["tests"])

    if not ok:
        await answer_with_retry(message, f"Qayta urinib ko‘ring:\n{feedback}")
        return

    solved_ids = [*user["solved"], task["id"]]
    next_id = get_next_unsolved_task_id(solved_ids, task["id"] + 1)
    updated = mark_solved(uid, task["id"], task["xp"], next_id)
    waiting_solution.discard(uid)

    next_lesson_message = (
        "Keyingi dars:"
        if next_id is not None
        else f"Siz barcha {len(TASKS)} ta Python mashqini yechdingiz!"
    )
    await answer_with_retry(
        message,
        f"Zo‘r! {feedback}\n"
        f"+{task['xp']} XP qo‘shildi. Jami XP: <b>{updated['xp']}</b>\n"
        f"{next_lesson_message}",
        parse_mode="HTML",
    )
    if next_id is not None:
        await send_lesson(message, get_task_by_id(updated["current_task_id"]))


async def main() -> None:
    app = web.Application()

    async def health(_request: web.Request) -> web.Response:
        return web.json_response({"status": "ok", "service": "kundalikmashqlarboti"})

    app.router.add_get("/", health)
    app.router.add_get("/health", health)

    port = int(os.getenv("PORT", "10000"))
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    logger.info("HTTP health server started on port %s", port)

    try:
        await dp.start_polling(bot)
    finally:
        await runner.cleanup()


if __name__ == "__main__":
    asyncio.run(main())