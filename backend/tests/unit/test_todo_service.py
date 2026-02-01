import pytest
from unittest.mock import Mock, MagicMock
from sqlalchemy.exc import IntegrityError
from backend.src.services.todo_service import TodoService
from backend.src.models.todo_task import TodoTask, TodoTaskCreate, TodoTaskUpdate


class TestTodoService:
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.mock_session = Mock()
        self.todo_service = TodoService(db_session=self.mock_session)
        
        # Create a mock todo task
        self.mock_todo = TodoTask(
            id="test-id",
            title="Test Task",
            description="Test Description",
            is_completed=False,
            user_id="user-id"
        )
        
        # Create mock todo data
        self.mock_todo_data = TodoTaskCreate(
            title="Test Task",
            description="Test Description",
            is_completed=False
        )

    def test_create_todo_success(self):
        """Test successful creation of a todo."""
        # Arrange
        self.mock_session.add = Mock()
        self.mock_session.commit = Mock()
        self.mock_session.refresh = Mock(return_value=self.mock_todo)
        
        # Act
        result = self.todo_service.create_todo(self.mock_todo_data, "user-id")
        
        # Assert
        assert result.title == "Test Task"
        assert result.description == "Test Description"
        assert result.user_id == "user-id"
        self.mock_session.add.assert_called_once()
        self.mock_session.commit.assert_called_once()

    def test_get_todos_by_user_success(self):
        """Test successful retrieval of todos for a user."""
        # Arrange
        mock_query = Mock()
        self.mock_session.exec = Mock(return_value=mock_query)
        mock_query.all = Mock(return_value=[self.mock_todo])
        
        # Act
        result = self.todo_service.get_todos_by_user("user-id")
        
        # Assert
        assert len(result) == 1
        assert result[0] == self.mock_todo

    def test_get_todo_by_id_success(self):
        """Test successful retrieval of a specific todo."""
        # Arrange
        mock_query = Mock()
        self.mock_session.exec = Mock(return_value=mock_query)
        mock_query.first = Mock(return_value=self.mock_todo)
        
        # Act
        result = self.todo_service.get_todo_by_id("test-id", "user-id")
        
        # Assert
        assert result == self.mock_todo

    def test_update_todo_success(self):
        """Test successful update of a todo."""
        # Arrange
        self.todo_service.get_todo_by_id = Mock(return_value=self.mock_todo)
        self.mock_session.add = Mock()
        self.mock_session.commit = Mock()
        self.mock_session.refresh = Mock()
        
        update_data = TodoTaskUpdate(title="Updated Title")
        
        # Act
        result = self.todo_service.update_todo("test-id", update_data, "user-id")
        
        # Assert
        assert result.title == "Updated Title"
        self.mock_session.add.assert_called_once()
        self.mock_session.commit.assert_called_once()

    def test_delete_todo_success(self):
        """Test successful deletion of a todo."""
        # Arrange
        self.todo_service.get_todo_by_id = Mock(return_value=self.mock_todo)
        self.mock_session.delete = Mock()
        self.mock_session.commit = Mock()
        
        # Act
        result = self.todo_service.delete_todo("test-id", "user-id")
        
        # Assert
        assert result is True
        self.mock_session.delete.assert_called_once()
        self.mock_session.commit.assert_called_once()