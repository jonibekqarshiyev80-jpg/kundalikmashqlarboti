import asyncio
import logging
import os
from typing import Any

from aiogram import Bot, Dispatcher, F
from aiogram.exceptions import TelegramNetworkError
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv

from checker import check_solution
from storage import get_user, mark_solved
from tasks import TASKS

load_dotenv()
bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
logger = logging.getLogger(__name__)

# Foydalanuvchi hozir yechim yuborish rejimida ekanini eslab qolamiz
waiting_solution: set[int] = set()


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


def get_task_by_id(task_id: int) -> dict:
    for task in TASKS:
        if task["id"] == task_id:
            return task
    return TASKS[0]


async def send_lesson(message: Message, task: dict) -> None:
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
        f"Yechilgan vazifalar soni: <b>{len(user['solved'])}</b>",
        parse_mode="HTML",
    )


@dp.message(Command("dars", "task"))
async def cmd_dars(message: Message) -> None:
    user = get_user(message.from_user.id)
    task = get_task_by_id(user["current_task_id"])
    await send_lesson(message, task)


@dp.message(F.text)
async def handle_code(message: Message) -> None:
    uid = message.from_user.id
    if uid not in waiting_solution:
        await answer_with_retry(message, "Avval /task buyrug‘i bilan vazifani oling.")
        return

    user = get_user(uid)
    task = get_task_by_id(user["current_task_id"])
    ok, feedback = check_solution(message.text, task["func_name"], task["tests"])

    if not ok:
        await answer_with_retry(message, f"Qayta urinib ko‘ring:\n{feedback}")
        return

    next_id = (task["id"] + 1) % len(TASKS)
    updated = mark_solved(uid, task["id"], task["xp"], next_id)
    waiting_solution.discard(uid)

    await answer_with_retry(
        message,
        f"Zo‘r! {feedback}\n"
        f"+{task['xp']} XP qo‘shildi. Jami XP: <b>{updated['xp']}</b>\n"
        "Keyingi dars:",
        parse_mode="HTML",
    )
    await send_lesson(message, get_task_by_id(updated["current_task_id"]))


async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())