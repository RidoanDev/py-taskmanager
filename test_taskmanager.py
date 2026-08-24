import os
import tempfile
import unittest

from taskmanager import TaskManager


class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.tmp.write(b"[]")
        self.tmp.close()
        self.manager = TaskManager(data_file=self.tmp.name)

    def tearDown(self):
        os.unlink(self.tmp.name)

    def test_add_task(self):
        task = self.manager.add("Buy groceries")
        self.assertEqual(task.title, "Buy groceries")
        self.assertFalse(task.done)
        self.assertEqual(len(self.manager.list()), 1)

    def test_complete_task(self):
        task = self.manager.add("Write report")
        completed = self.manager.complete(task.id)
        self.assertTrue(completed.done)

    def test_remove_task(self):
        task = self.manager.add("Temporary task")
        self.assertTrue(self.manager.remove(task.id))
        self.assertEqual(len(self.manager.list()), 0)

    def test_pending_only_filter(self):
        t1 = self.manager.add("Task 1")
        self.manager.add("Task 2")
        self.manager.complete(t1.id)
        pending = self.manager.list(show_done=False)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0].title, "Task 2")


if __name__ == "__main__":
    unittest.main()
