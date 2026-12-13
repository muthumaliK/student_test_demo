import unittest

from task_manager import TaskManager


class TaskManagerTests(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()

    def test_new_task_is_open(self):
        task = self.manager.add_task("Read notes")
        self.assertFalse(task.done)

    def test_title_is_trimmed(self):
        task = self.manager.add_task("  Book a room  ")
        self.assertEqual(task.title, "Book a room")

    def test_tasks_have_distinct_ids(self):
        first = self.manager.add_task("Read notes")
        second = self.manager.add_task("Submit report")
        self.assertNotEqual(first.id, second.id)

    def test_complete_second_task(self):
        first = self.manager.add_task("Read notes")
        second = self.manager.add_task("Submit report")
        self.manager.complete_task(second.id)
        self.assertTrue(second.done)
        self.assertFalse(first.done)

    def test_unknown_id_leaves_list_unchanged(self):
        task = self.manager.add_task("Read notes")
        with self.assertRaises(ValueError):
            self.manager.complete_task(99)
        self.assertFalse(task.done)
