"""Run the interactive task manager."""
from task_manager import TaskManager


def main():
    manager = TaskManager()
    print("Task manager | Your list resets when you quit.")
    while True:
        choice = input("\n[A]dd  [L]ist  [C]omplete  [Q]uit > ").strip().lower()
        try:
            if choice == "a":
                task = manager.add_task(input("Title > "))
                print(f"Added task {task.id}.")
            elif choice == "l":
                if not manager.tasks:
                    print("No tasks yet.")
                for task in manager.tasks:
                    status = "done" if task.done else "open"
                    print(f"{task.id} [{status}] {task.title}")
            elif choice == "c":
                raw = input("Task ID > ")
                try:
                    task_id = int(raw)
                except ValueError:
                    print("Enter a numeric task ID.")
                    continue
                manager.complete_task(task_id)
                print("Task updated. Choose L to check your list.")
            elif choice == "q":
                return
            else:
                print("Choose A, L, C or Q.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
