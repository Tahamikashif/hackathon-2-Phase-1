"""
Basic tests for the Todo Evolution System.

This module contains basic tests to verify that the core functionality
of the todo application works as expected.
"""
import unittest
from datetime import datetime
from src.models.task import Task
from src.services.todo_service import TodoService


class TestTaskModel(unittest.TestCase):
    """Test cases for the Task model."""
    
    def test_task_creation_valid_data(self):
        """Test creating a task with valid data."""
        task = Task(
            id=1,
            title="Test Task",
            description="Test Description",
            status=False,
            created_at=datetime.now()
        )
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.status)
    
    def test_task_title_length_validation(self):
        """Test that task title length is validated."""
        # Test title that's too short
        with self.assertRaises(ValueError):
            Task(
                id=1,
                title="",  # Empty title should fail
                description="Test Description",
                status=False,
                created_at=datetime.now()
            )
        
        # Test title that's too long
        with self.assertRaises(ValueError):
            Task(
                id=1,
                title="a" * 101,  # Too long title should fail
                description="Test Description",
                status=False,
                created_at=datetime.now()
            )
        
        # Test valid title length
        try:
            Task(
                id=1,
                title="a" * 100,  # Exactly 100 chars should be OK
                description="Test Description",
                status=False,
                created_at=datetime.now()
            )
        except ValueError:
            self.fail("Valid title length raised ValueError unexpectedly")
    
    def test_task_description_length_validation(self):
        """Test that task description length is validated."""
        # Test description that's too long
        with self.assertRaises(ValueError):
            Task(
                id=1,
                title="Test Task",
                description="a" * 501,  # Too long description should fail
                status=False,
                created_at=datetime.now()
            )
        
        # Test valid description length
        try:
            Task(
                id=1,
                title="Test Task",
                description="a" * 500,  # Exactly 500 chars should be OK
                status=False,
                created_at=datetime.now()
            )
        except ValueError:
            self.fail("Valid description length raised ValueError unexpectedly")
    
    def test_task_id_validation(self):
        """Test that task ID is validated."""
        # Test negative ID
        with self.assertRaises(ValueError):
            Task(
                id=-1,
                title="Test Task",
                description="Test Description",
                status=False,
                created_at=datetime.now()
            )
        
        # Test zero ID
        with self.assertRaises(ValueError):
            Task(
                id=0,
                title="Test Task",
                description="Test Description",
                status=False,
                created_at=datetime.now()
            )


class TestTodoService(unittest.TestCase):
    """Test cases for the TodoService."""
    
    def setUp(self):
        """Set up a fresh TodoService for each test."""
        self.service = TodoService()
    
    def test_add_task(self):
        """Test adding a task."""
        task = self.service.add_task("Test Task", "Test Description")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.status)  # New tasks should be incomplete by default
    
    def test_get_task(self):
        """Test retrieving a specific task."""
        task = self.service.add_task("Test Task", "Test Description")
        retrieved_task = self.service.get_task(task.id)
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.id, task.id)
        self.assertEqual(retrieved_task.title, task.title)
    
    def test_get_all_tasks(self):
        """Test retrieving all tasks."""
        # Add a few tasks
        task1 = self.service.add_task("Task 1", "Description 1")
        task2 = self.service.add_task("Task 2", "Description 2")
        task3 = self.service.add_task("Task 3", "Description 3")
        
        all_tasks = self.service.get_all_tasks()
        
        self.assertEqual(len(all_tasks), 3)
        self.assertEqual(all_tasks[0].id, task1.id)
        self.assertEqual(all_tasks[1].id, task2.id)
        self.assertEqual(all_tasks[2].id, task3.id)
    
    def test_update_task(self):
        """Test updating a task's title and description."""
        task = self.service.add_task("Original Title", "Original Description")
        
        # Update both title and description
        updated_task = self.service.update_task(task.id, "New Title", "New Description")
        
        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")
        
        # Verify the update in storage
        retrieved_task = self.service.get_task(task.id)
        self.assertEqual(retrieved_task.title, "New Title")
        self.assertEqual(retrieved_task.description, "New Description")
    
    def test_update_task_partial(self):
        """Test updating only title or description."""
        task = self.service.add_task("Original Title", "Original Description")
        
        # Update only the title
        updated_task = self.service.update_task(task.id, title="New Title")
        
        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "Original Description")  # Should remain unchanged
        
        # Update only the description
        updated_task = self.service.update_task(task.id, description="New Description")
        
        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "New Title")  # Should remain unchanged
        self.assertEqual(updated_task.description, "New Description")
    
    def test_delete_task(self):
        """Test deleting a task."""
        task = self.service.add_task("Test Task", "Test Description")
        
        # Verify task exists
        self.assertIsNotNone(self.service.get_task(task.id))
        
        # Delete the task
        result = self.service.delete_task(task.id)
        self.assertTrue(result)
        
        # Verify task no longer exists
        self.assertIsNone(self.service.get_task(task.id))
    
    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist."""
        result = self.service.delete_task(999)
        self.assertFalse(result)
    
    def test_mark_complete(self):
        """Test marking a task as complete."""
        task = self.service.add_task("Test Task", "Test Description")
        
        # Initially should be incomplete
        self.assertFalse(task.status)
        
        # Mark as complete
        result = self.service.mark_complete(task.id)
        self.assertTrue(result)
        
        # Verify status is updated
        updated_task = self.service.get_task(task.id)
        self.assertTrue(updated_task.status)
    
    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.service.add_task("Test Task", "Test Description")
        
        # Mark as complete first
        self.service.mark_complete(task.id)
        task_after_complete = self.service.get_task(task.id)
        self.assertTrue(task_after_complete.status)
        
        # Mark as incomplete
        result = self.service.mark_incomplete(task.id)
        self.assertTrue(result)
        
        # Verify status is updated
        updated_task = self.service.get_task(task.id)
        self.assertFalse(updated_task.status)
    
    def test_mark_nonexistent_task(self):
        """Test marking complete/incomplete for a task that doesn't exist."""
        result_complete = self.service.mark_complete(999)
        result_incomplete = self.service.mark_incomplete(999)
        
        self.assertFalse(result_complete)
        self.assertFalse(result_incomplete)


if __name__ == '__main__':
    unittest.main()