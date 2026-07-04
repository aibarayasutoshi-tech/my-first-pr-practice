import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import todo


class TodoTestCase(unittest.TestCase):
    def setUp(self):
        fd, self.tmp_path = tempfile.mkstemp(suffix=".json")
        os.close(fd)
        os.remove(self.tmp_path)
        self.patcher = patch.object(todo, "TODO_FILE", self.tmp_path)
        self.patcher.start()

    def tearDown(self):
        self.patcher.stop()
        if os.path.exists(self.tmp_path):
            os.remove(self.tmp_path)

    def test_add_task_appends_new_task(self):
        tasks = []
        todo.add_task(tasks, "Buy milk")
        self.assertEqual(tasks, [{"title": "Buy milk", "done": False}])

    def test_list_tasks_empty(self):
        out = io.StringIO()
        with redirect_stdout(out):
            todo.list_tasks([])
        self.assertIn("No tasks.", out.getvalue())

    def test_list_tasks_shows_status(self):
        tasks = [
            {"title": "Task A", "done": True},
            {"title": "Task B", "done": False},
        ]
        out = io.StringIO()
        with redirect_stdout(out):
            todo.list_tasks(tasks)
        output = out.getvalue()
        self.assertIn("[x] 1. Task A", output)
        self.assertIn("[ ] 2. Task B", output)

    def test_complete_task_marks_done(self):
        tasks = [{"title": "Task A", "done": False}]
        todo.complete_task(tasks, 1)
        self.assertTrue(tasks[0]["done"])

    def test_complete_task_invalid_index(self):
        tasks = [{"title": "Task A", "done": False}]
        out = io.StringIO()
        with redirect_stdout(out):
            todo.complete_task(tasks, 5)
        self.assertIn("Invalid task number.", out.getvalue())
        self.assertFalse(tasks[0]["done"])

    def test_delete_task_removes_middle_task(self):
        tasks = [
            {"title": "Task A", "done": False},
            {"title": "Task B", "done": False},
            {"title": "Task C", "done": False},
        ]
        todo.delete_task(tasks, 2)
        self.assertEqual([t["title"] for t in tasks], ["Task A", "Task C"])

    def test_delete_task_invalid_index(self):
        tasks = [{"title": "Task A", "done": False}]
        out = io.StringIO()
        with redirect_stdout(out):
            todo.delete_task(tasks, 0)
        self.assertIn("Invalid task number.", out.getvalue())
        self.assertEqual(len(tasks), 1)


if __name__ == "__main__":
    unittest.main()
