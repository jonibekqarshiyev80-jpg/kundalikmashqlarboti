import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import storage
from tasks import (
    LEGACY_TASK_ID_TO_ID,
    TASKS,
    get_next_unsolved_task_id,
)


class TaskProgressionTests(unittest.TestCase):
    def test_course_has_more_tasks_and_unique_ids(self):
        task_ids = [task["id"] for task in TASKS]

        self.assertGreater(len(TASKS), 50)
        self.assertEqual(len(task_ids), len(set(task_ids)))

    def test_next_task_skips_solved_tasks_and_stops_when_complete(self):
        self.assertEqual(get_next_unsolved_task_id([0, 1], 0), 2)
        self.assertEqual(get_next_unsolved_task_id([0, 2], 2), 3)
        self.assertIsNone(get_next_unsolved_task_id(list(range(len(TASKS))), 0))

    def test_legacy_progress_is_migrated_without_losing_solved_tasks(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "users.json"
            db_path.write_text(
                json.dumps(
                    {
                        "123": {
                            "xp": 30,
                            "solved": [0, 1, 2],
                            "current_task_id": 0,
                            "task_id_base": 0,
                        }
                    }
                ),
                encoding="utf-8",
            )
            with patch.object(storage, "DB_PATH", db_path):
                user = storage.get_user(123)

            expected_solved = [
                LEGACY_TASK_ID_TO_ID[task_id] for task_id in [0, 1, 2]
            ]
            self.assertEqual(user["solved"], expected_solved)
            self.assertNotIn(user["current_task_id"], expected_solved)
            self.assertEqual(user["xp"], 30)

    def test_completed_task_and_next_task_are_saved(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "users.json"
            db_path.write_text(
                json.dumps(
                    {
                        "123": {
                            "xp": 0,
                            "solved": [],
                            "current_task_id": 0,
                            "task_id_base": 0,
                            "course_version": storage.COURSE_VERSION,
                        }
                    }
                ),
                encoding="utf-8",
            )
            with patch.object(storage, "DB_PATH", db_path):
                user = storage.mark_solved(123, 0, 10, 1)
                reloaded_user = storage.get_user(123)

            self.assertEqual(user["solved"], [0])
            self.assertEqual(reloaded_user["current_task_id"], 1)
            self.assertEqual(reloaded_user["xp"], 10)


if __name__ == "__main__":
    unittest.main()
