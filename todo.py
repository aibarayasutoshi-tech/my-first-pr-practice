import argparse
import json
import os

TODO_FILE = "todo.json"


def load_tasks():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def add_task(tasks, title):
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f"Added: {title}")


def list_tasks(tasks):
    if not tasks:
        print("No tasks.")
        return
    for i, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        print(f"[{status}] {i}. {task['title']}")


def complete_task(tasks, index):
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
        save_tasks(tasks)
        print(f"Completed: {tasks[index - 1]['title']}")
    else:
        print("Invalid task number.")


def delete_task(tasks, index):
    if 1 <= index < len(tasks):
        removed = tasks.pop(index - 1)
        save_tasks(tasks)
        print(f"Deleted: {removed['title']}")
    else:
        print("Invalid task number.")


def build_parser():
    parser = argparse.ArgumentParser(description="Simple command-line ToDo list manager")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task title")

    subparsers.add_parser("list", help="List all tasks")

    done_parser = subparsers.add_parser("done", help="Mark a task as completed")
    done_parser.add_argument("index", type=int, help="Task number")

    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("index", type=int, help="Task number")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    tasks = load_tasks()

    if args.command == "add":
        add_task(tasks, args.title)
    elif args.command == "list":
        list_tasks(tasks)
    elif args.command == "done":
        complete_task(tasks, args.index)
    elif args.command == "delete":
        delete_task(tasks, args.index)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
