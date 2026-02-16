"""Rich-based CLI menu for the to-do application."""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from todo_app.models import (
    Priority,
    Status,
    Task,
    TaskNotFoundError,
    ValidationError,
)
from todo_app.service import TodoService

console = Console()

PRIORITY_COLORS: dict[str, str] = {
    "high": "red",
    "medium": "yellow",
    "low": "green",
}

STATUS_COLORS: dict[str, str] = {
    "pending": "yellow",
    "completed": "green",
}


def _display_tasks_table(tasks: list[Task]) -> None:
    """Display tasks in a Rich-formatted table.

    Args:
        tasks: List of tasks to display.
    """
    if not tasks:
        console.print("[yellow]No tasks yet. Add your first task![/yellow]")
        return

    table = Table()
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Title")
    table.add_column("Priority")
    table.add_column("Status")
    table.add_column("Created")

    for task in tasks:
        p_color = PRIORITY_COLORS.get(task.priority.value, "white")
        s_color = STATUS_COLORS.get(task.status.value, "white")

        table.add_row(
            str(task.id),
            task.title,
            f"[{p_color}]{task.priority.value}[/{p_color}]",
            f"[{s_color}]{task.status.value}[/{s_color}]",
            task.created_at.strftime("%Y-%m-%d"),
        )

    console.print(table)


def _read_task_id(prompt: str) -> int | None:
    """Prompt the user for a task ID and validate it.

    Args:
        prompt: The prompt message to display.

    Returns:
        The parsed integer ID, or None if input is invalid.
    """
    raw = console.input(prompt)
    try:
        return int(raw)
    except ValueError:
        console.print("[red]Error: Please enter a valid number.[/red]")
        return None


def _read_priority(prompt: str, allow_empty: bool = False) -> Priority | None:
    """Prompt the user for a priority value and validate it.

    Args:
        prompt: The prompt message to display.
        allow_empty: If True, empty input returns None (skip).

    Returns:
        The parsed Priority, or None if skipped or invalid.
    """
    raw = console.input(prompt).strip().lower()

    if not raw and allow_empty:
        return None

    if not raw:
        return Priority.MEDIUM

    try:
        return Priority(raw)
    except ValueError:
        console.print(
            "[red]Error: Invalid priority. Choose from: low, medium, high.[/red]"
        )
        return None


def _handle_add_task(service: TodoService) -> None:
    """Handle the 'Add Task' menu option.

    Args:
        service: The TodoService instance.
    """
    title = console.input("Task title: ").strip()
    if not title:
        console.print("[red]Error: Title cannot be empty.[/red]")
        return

    description = console.input("Description: ")
    priority = _read_priority("Priority (low/medium/high): ")
    if priority is None:
        return

    try:
        task = service.add_task(title, description, priority)
        console.print(f"[green]Task #{task.id} created successfully.[/green]")
    except ValidationError as e:
        console.print(f"[red]Error: {e}[/red]")


def _handle_view_tasks(service: TodoService) -> None:
    """Handle the 'View Tasks' menu option.

    Args:
        service: The TodoService instance.
    """
    tasks = service.get_all_tasks()
    _display_tasks_table(tasks)


def _handle_update_task(service: TodoService) -> None:
    """Handle the 'Update Task' menu option.

    Args:
        service: The TodoService instance.
    """
    task_id = _read_task_id("Task ID to update: ")
    if task_id is None:
        return

    title_input = console.input("New title (Enter to skip): ").strip()
    title: str | None = title_input if title_input else None

    desc_input = console.input("New description (Enter to skip): ")
    description: str | None = desc_input if desc_input else None

    priority = _read_priority("New priority (Enter to skip): ", allow_empty=True)

    try:
        task = service.update_task(
            task_id, title=title, description=description, priority=priority
        )
        console.print(f"[green]Task #{task.id} updated successfully.[/green]")
    except TaskNotFoundError:
        console.print(f"[red]Error: Task #{task_id} not found.[/red]")
    except ValidationError as e:
        console.print(f"[red]Error: {e}[/red]")


def _handle_delete_task(service: TodoService) -> None:
    """Handle the 'Delete Task' menu option.

    Args:
        service: The TodoService instance.
    """
    task_id = _read_task_id("Task ID to delete: ")
    if task_id is None:
        return

    task = service.get_by_id(task_id)
    if task is None:
        console.print(f"[red]Error: Task #{task_id} not found.[/red]")
        return

    console.print(f"  Title: {task.title}")
    console.print(f"  Priority: {task.priority.value}")
    confirm = console.input(f"Delete task #{task_id}? (yes/no): ").strip().lower()

    if confirm == "yes":
        service.delete_task(task_id)
        console.print(f"[green]Task #{task_id} deleted.[/green]")
    else:
        console.print("[yellow]Deletion cancelled.[/yellow]")


def _handle_mark_complete(service: TodoService) -> None:
    """Handle the 'Mark Complete' menu option.

    Args:
        service: The TodoService instance.
    """
    task_id = _read_task_id("Task ID to toggle: ")
    if task_id is None:
        return

    try:
        task = service.toggle_complete(task_id)
        console.print(f"[green]Task #{task.id} marked as {task.status.value}.[/green]")
    except TaskNotFoundError:
        console.print(f"[red]Error: Task #{task_id} not found.[/red]")


def _handle_filter_tasks(service: TodoService) -> None:
    """Handle the 'Filter Tasks' menu option.

    Args:
        service: The TodoService instance.
    """
    filter_type = console.input("Filter by (status/priority): ").strip().lower()

    if filter_type == "status":
        status_input = console.input("Status (pending/completed): ").strip().lower()
        try:
            status = Status(status_input)
        except ValueError:
            console.print("[red]Error: Choose 'pending' or 'completed'.[/red]")
            return
        tasks = service.filter_by_status(status)
    elif filter_type == "priority":
        priority_input = console.input("Priority (low/medium/high): ").strip().lower()
        try:
            priority = Priority(priority_input)
        except ValueError:
            console.print("[red]Error: Choose 'low', 'medium', or 'high'.[/red]")
            return
        tasks = service.filter_by_priority(priority)
    else:
        console.print("[red]Error: Choose 'status' or 'priority'.[/red]")
        return

    if not tasks:
        console.print("[yellow]No tasks match the filter.[/yellow]")
    else:
        _display_tasks_table(tasks)


def _display_menu() -> None:
    """Display the main application menu."""
    menu_text = (
        "  1. Add Task\n"
        "  2. View Tasks\n"
        "  3. Update Task\n"
        "  4. Delete Task\n"
        "  5. Mark Complete\n"
        "  6. Filter Tasks\n"
        "  7. Exit"
    )
    console.print(Panel(menu_text, title="To-Do Application Menu"))


def main() -> None:
    """Run the to-do application main loop."""
    service = TodoService()

    handlers: dict[str, object] = {
        "1": lambda: _handle_add_task(service),
        "2": lambda: _handle_view_tasks(service),
        "3": lambda: _handle_update_task(service),
        "4": lambda: _handle_delete_task(service),
        "5": lambda: _handle_mark_complete(service),
        "6": lambda: _handle_filter_tasks(service),
    }

    try:
        while True:
            _display_menu()
            choice = console.input("Select option [1-7]: ").strip()

            if choice == "7":
                console.print("[bold]Goodbye![/bold]")
                break

            handler = handlers.get(choice)
            if handler is not None and callable(handler):
                try:
                    handler()
                except Exception as e:
                    console.print(f"[red]An unexpected error occurred: {e}[/red]")
            else:
                console.print("[red]Error: Invalid option. Please choose 1-7.[/red]")

            console.print()
    except KeyboardInterrupt:
        console.print("\n[bold]Goodbye![/bold]")
