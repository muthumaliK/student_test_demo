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

    def test_completing_second_task_with_same_title(self):
        manager = TaskManager()
        first = manager.add_task("Read notes")
        second = manager.add_task("Read notes")
        manager.complete_task(second.id)
        self.assertEqual((first.done, second.done), (False, True))

    def test_empty_title_rejected(self):
        manager = TaskManager()
        with self.assertRaises(ValueError):
            manager.add_task("")

    def test_spaces_only_rejected(self):
        manager = TaskManager()
        with self.assertRaises(ValueError):
            manager.add_task("   ")

    def test_single_character_accepted(self):
        manager = TaskManager()
        task = manager.add_task("A")
        self.assertEqual(task.title, "A")

    def test_title_trimmed(self):
        manager = TaskManager()
        task = manager.add_task("  Read notes  ")
        self.assertEqual(task.title, "Read notes")

    def test_100_characters_accepted(self):
        manager = TaskManager()
        task = manager.add_task("a" * 100)
        self.assertEqual(len(task.title), 100)

    def test_101_characters_rejected(self):
        manager = TaskManager()
        with self.assertRaises(ValueError):
            manager.add_task("a" * 101)

    def test_invalid_title_preserves_existing_tasks(self):
        manager = TaskManager()
        manager.add_task("Read notes")
        with self.assertRaises(ValueError):
            manager.add_task("")
        self.assertEqual(len(manager.tasks), 1)
        self.assertEqual(manager.tasks[0].title, "Read notes")