import json
from pathlib import Path

from tasks import LEGACY_TASK_ID_TO_ID, get_next_unsolved_task_id

DB_PATH = Path("users.json")
TASK_ID_BASE = 0
COURSE_VERSION = 2


def load_users() -> dict:
    if not DB_PATH.exists():
        return {}
    return json.loads(DB_PATH.read_text(encoding="utf-8"))


def save_users(data: dict) -> None:
    DB_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def get_user(user_id: int) -> dict:
    users = load_users()
    key = str(user_id)
    if key not in users:
        users[key] = {
            "xp": 0,
            "solved": [],
            "current_task_id": 0,
            "task_id_base": TASK_ID_BASE,
            "course_version": COURSE_VERSION,
        }
        save_users(users)
        return users[key]

    user = users[key]
    changed = False
    if user.get("task_id_base") != TASK_ID_BASE:
        user["current_task_id"] = max(user.get("current_task_id", 1) - 1, 0)
        user["solved"] = [task_id - 1 for task_id in user.get("solved", []) if task_id > 0]
        user["task_id_base"] = TASK_ID_BASE
        changed = True
    if "course_version" not in user:
        user["solved"] = [
            LEGACY_TASK_ID_TO_ID[task_id]
            for task_id in user.get("solved", [])
            if task_id in LEGACY_TASK_ID_TO_ID
        ]
        legacy_current_id = LEGACY_TASK_ID_TO_ID.get(user.get("current_task_id"), 0)
        if legacy_current_id in user["solved"]:
            legacy_current_id += 1
        user["current_task_id"] = get_next_unsolved_task_id(
            user["solved"], legacy_current_id
        )
        user["course_version"] = COURSE_VERSION
        changed = True
    if user.get("course_version") != COURSE_VERSION:
        user["current_task_id"] = 0
        user["solved"] = []
        user["course_version"] = COURSE_VERSION
        changed = True
    if changed:
        save_users(users)
    return user


def mark_solved(
    user_id: int, task_id: int, xp_gain: int, next_task_id: int | None
) -> dict:
    users = load_users()
    key = str(user_id)
    user = users[key]
    if task_id not in user["solved"]:
        user["solved"].append(task_id)
        user["xp"] += xp_gain
    user["current_task_id"] = next_task_id
    save_users(users)
    return user


def set_current_task_id(user_id: int, task_id: int) -> dict:
    users = load_users()
    user = users[str(user_id)]
    user["current_task_id"] = task_id
    save_users(users)
    return user
