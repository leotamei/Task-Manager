from datetime import datetime
# Import validation functions
from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
  try:
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)
  except ValueError as e:
    print(f"Error: {e}")
    return

  task = {
      "title": title.strip(),
      "description": description.strip(),
      "due_date": due_date.strip(),
      "completed": False,
  }
  tasks.append(task)
  print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
  if len(tasks) == 0:
    print("No tasks available to mark as complete.")
    return

  if 0 <= index < len(tasks):
    tasks[index]["completed"] = True
    print("Task marked as complete!")
  else:
    print("Invalid task index. Please try again.")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
  pending_tasks = [
      (i, task) for i, task in enumerate(tasks) if not task["completed"]
  ]

  if len(pending_tasks) == 0:
    print("No pending tasks.")
    return

  print("\nPending Tasks:")
  for i, task in pending_tasks:
    print(
        f"{i + 1}. {task['title']} - {task['description']} (Due:"
        f" {task['due_date']})"
    )


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
  if len(tasks) == 0:
    return 0.0

  completed_count = sum(1 for task in tasks if task["completed"])
  progress = (completed_count / len(tasks)) * 100
  return progress