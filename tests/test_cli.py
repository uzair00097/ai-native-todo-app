"""Tests for CLI menu and interaction."""

from unittest.mock import MagicMock, patch

from todo_app.cli import (
    _display_menu,
    _handle_add_task,
    _handle_delete_task,
    _handle_filter_tasks,
    _handle_mark_complete,
    _handle_update_task,
    _handle_view_tasks,
    _read_priority,
    _read_task_id,
    main,
)
from todo_app.models import Priority, Status
from todo_app.service import TodoService


class TestDisplayMenu:
    """Tests for menu display."""

    @patch("todo_app.cli.console")
    def test_menu_displays_seven_options(self, mock_console: MagicMock) -> None:
        _display_menu()
        mock_console.print.assert_called_once()
        panel = mock_console.print.call_args[0][0]
        rendered = str(panel.renderable)
        for option in [
            "Add Task",
            "View Tasks",
            "Update Task",
            "Delete Task",
            "Mark Complete",
            "Filter Tasks",
            "Exit",
        ]:
            assert option in rendered


class TestReadTaskId:
    """Tests for _read_task_id input validation."""

    @patch("todo_app.cli.console")
    def test_valid_numeric_input(self, mock_console: MagicMock) -> None:
        mock_console.input.return_value = "5"
        result = _read_task_id("ID: ")
        assert result == 5

    @patch("todo_app.cli.console")
    def test_non_numeric_input(self, mock_console: MagicMock) -> None:
        mock_console.input.return_value = "abc"
        result = _read_task_id("ID: ")
        assert result is None
        mock_console.print.assert_called()


class TestReadPriority:
    """Tests for _read_priority input validation."""

    @patch("todo_app.cli.console")
    def test_valid_priority(self, mock_console: MagicMock) -> None:
        mock_console.input.return_value = "high"
        result = _read_priority("Priority: ")
        assert result == Priority.HIGH

    @patch("todo_app.cli.console")
    def test_invalid_priority(self, mock_console: MagicMock) -> None:
        mock_console.input.return_value = "urgent"
        result = _read_priority("Priority: ")
        assert result is None

    @patch("todo_app.cli.console")
    def test_empty_with_allow(self, mock_console: MagicMock) -> None:
        mock_console.input.return_value = ""
        result = _read_priority("Priority: ", allow_empty=True)
        assert result is None

    @patch("todo_app.cli.console")
    def test_empty_defaults_medium(self, mock_console: MagicMock) -> None:
        mock_console.input.return_value = ""
        result = _read_priority("Priority: ")
        assert result == Priority.MEDIUM


class TestHandleAddTask:
    """Tests for add task handler."""

    @patch("todo_app.cli.console")
    def test_add_task_success(self, mock_console: MagicMock) -> None:
        mock_console.input.side_effect = ["Buy milk", "From store", "high"]
        service = TodoService()
        _handle_add_task(service)
        assert len(service.get_all_tasks()) == 1
        assert service.get_all_tasks()[0].title == "Buy milk"

    @patch("todo_app.cli.console")
    def test_add_task_empty_title(self, mock_console: MagicMock) -> None:
        mock_console.input.side_effect = [""]
        service = TodoService()
        _handle_add_task(service)
        assert len(service.get_all_tasks()) == 0


class TestHandleViewTasks:
    """Tests for view tasks handler."""

    @patch("todo_app.cli.console")
    def test_view_empty(self, mock_console: MagicMock) -> None:
        service = TodoService()
        _handle_view_tasks(service)
        mock_console.print.assert_called()

    @patch("todo_app.cli.console")
    def test_view_with_tasks(self, mock_console: MagicMock) -> None:
        service = TodoService()
        service.add_task("Test task")
        _handle_view_tasks(service)
        mock_console.print.assert_called()


class TestHandleUpdateTask:
    """Tests for update task handler."""

    @patch("todo_app.cli.console")
    def test_update_task_success(self, mock_console: MagicMock) -> None:
        service = TodoService()
        service.add_task("Original")
        mock_console.input.side_effect = ["1", "Updated", "", ""]
        _handle_update_task(service)
        assert service.get_by_id(1) is not None
        task = service.get_by_id(1)
        assert task is not None
        assert task.title == "Updated"

    @patch("todo_app.cli.console")
    def test_update_nonexistent(self, mock_console: MagicMock) -> None:
        service = TodoService()
        mock_console.input.side_effect = ["99", "Title", "", ""]
        _handle_update_task(service)
        mock_console.print.assert_called()


class TestHandleDeleteTask:
    """Tests for delete task handler."""

    @patch("todo_app.cli.console")
    def test_delete_confirmed(self, mock_console: MagicMock) -> None:
        service = TodoService()
        service.add_task("To delete")
        mock_console.input.side_effect = ["1", "yes"]
        _handle_delete_task(service)
        assert len(service.get_all_tasks()) == 0

    @patch("todo_app.cli.console")
    def test_delete_cancelled(self, mock_console: MagicMock) -> None:
        service = TodoService()
        service.add_task("Keep this")
        mock_console.input.side_effect = ["1", "no"]
        _handle_delete_task(service)
        assert len(service.get_all_tasks()) == 1


class TestHandleMarkComplete:
    """Tests for mark complete handler."""

    @patch("todo_app.cli.console")
    def test_toggle_success(self, mock_console: MagicMock) -> None:
        service = TodoService()
        service.add_task("Test")
        mock_console.input.return_value = "1"
        _handle_mark_complete(service)
        task = service.get_by_id(1)
        assert task is not None
        assert task.status == Status.COMPLETED


class TestHandleFilterTasks:
    """Tests for filter tasks handler."""

    @patch("todo_app.cli.console")
    def test_filter_by_status(self, mock_console: MagicMock) -> None:
        service = TodoService()
        service.add_task("Test")
        mock_console.input.side_effect = ["status", "pending"]
        _handle_filter_tasks(service)
        mock_console.print.assert_called()

    @patch("todo_app.cli.console")
    def test_filter_by_priority(self, mock_console: MagicMock) -> None:
        service = TodoService()
        service.add_task("Test", priority=Priority.HIGH)
        mock_console.input.side_effect = ["priority", "high"]
        _handle_filter_tasks(service)
        mock_console.print.assert_called()

    @patch("todo_app.cli.console")
    def test_filter_invalid_type(self, mock_console: MagicMock) -> None:
        service = TodoService()
        mock_console.input.return_value = "invalid"
        _handle_filter_tasks(service)
        mock_console.print.assert_called()


class TestMain:
    """Tests for main loop."""

    @patch("todo_app.cli.console")
    def test_exit_option(self, mock_console: MagicMock) -> None:
        mock_console.input.return_value = "7"
        main()
        calls = [str(c) for c in mock_console.print.call_args_list]
        goodbye_found = any("Goodbye" in c for c in calls)
        assert goodbye_found

    @patch("todo_app.cli.console")
    def test_invalid_option(self, mock_console: MagicMock) -> None:
        mock_console.input.side_effect = ["99", "7"]
        main()
        calls = [str(c) for c in mock_console.print.call_args_list]
        error_found = any("Invalid" in c for c in calls)
        assert error_found
