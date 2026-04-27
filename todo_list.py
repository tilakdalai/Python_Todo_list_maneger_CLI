import json
import os
from datetime import datetime
from typing import List, Dict

DATA_FILE = "tasks.json"

# ---------------- FILE HANDLER ----------------

def load_tasks() -> List[Dict]:
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("⚠ Corrupted file detected. Starting fresh.")
        return []


def save_tasks(tasks: List[Dict]):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# ---------------- TASK LOGIC ----------------

def add_task(tasks: List[Dict]):
    title = input("Enter task: ")
    priority = input("Priority (low/medium/high): ").lower()
    due_date = input("Due date (YYYY-MM-DD or leave blank): ")
    tags = input("Tags (comma separated): ").split(",")

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority,
        "due_date": due_date if due_date else None,
        "tags": [t.strip() for t in tags if t.strip()],
        "done": False,
        "created_at": str(datetime.now())
    }

    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added!")


def view_tasks(tasks: List[Dict]):
    if not tasks:
        print("No tasks available.")
        return

    print("\n--- TASK LIST ---")
    for task in tasks:
        status = "✔" if task["done"] else "✘"
        overdue = ""
        if task["due_date"]:
            try:
                due = datetime.strptime(task["due_date"], "%Y-%m-%d")
                if not task["done"] and due < datetime.now():
                    overdue = "⚠ OVERDUE"
            except:
                pass

        print(f"[{task['id']}] {status} {task['title']} ({task['priority']}) {overdue}")
        print(f"    Tags: {', '.join(task['tags'])}")
        print(f"    Due: {task['due_date']}")


def mark_done(tasks: List[Dict]):
    task_id = int(input("Enter task ID to mark done: "))
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("✔ Task completed!")
            return
    print("Task not found.")


def delete_task(tasks: List[Dict]):
    task_id = int(input("Enter task ID to delete: "))
    new_tasks = [t for t in tasks if t["id"] != task_id]

    # Reassign IDs
    for i, t in enumerate(new_tasks, start=1):
        t["id"] = i

    save_tasks(new_tasks)
    print("🗑 Task deleted!")
    return new_tasks


def search_tasks(tasks: List[Dict]):
    keyword = input("Enter keyword: ").lower()
    results = [t for t in tasks if keyword in t["title"].lower()]

    if not results:
        print("No matching tasks.")
        return

    for t in results:
        print(f"[{t['id']}] {t['title']}")


def stats(tasks: List[Dict]):
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    pending = total - done

    print("\n--- STATS ---")
    print(f"Total: {total}")
    print(f"Completed: {done}")
    print(f"Pending: {pending}")
    if total > 0:
        print(f"Completion Rate: {(done/total)*100:.2f}%")

# ---------------- MAIN CLI ----------------

def main():
    tasks = load_tasks()

    while True:
        print("""
====== TO-DO MANAGER ======
1. Add Task
2. View Tasks
3. Mark Task Done
4. Delete Task
5. Search Tasks
6. Stats
7. Exit
""")

        choice = input("Choose option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            tasks = delete_task(tasks)
        elif choice == "5":
            search_tasks(tasks)
        elif choice == "6":
            stats(tasks)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
