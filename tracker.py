import json
from datetime import datetime

DATA_FILE = "data.json"


def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def add_task(task, priority):
    data = load_data()
    data.append({
        "task": task,
        "priority": priority,
        "done": False,
        "date": str(datetime.now().date())
    })
    save_data(data)
    print("✅ Task added successfully")


def list_tasks():
    data = load_data()
    if not data:
        print("\nNo tasks found.\n")
        return

    print("\nYour Tasks:\n")
    for i, t in enumerate(data, 1):
        status = "✔" if t["done"] else "❌"
        print(f"{i}. {t['task']} | Priority: {t['priority'].upper()} | {status}")


def mark_done(index):
    data = load_data()
    if index < 0 or index >= len(data):
        print("❌ Invalid task number")
        return

    data[index]["done"] = True
    save_data(data)
    print("🎯 Task marked as completed")


def delete_task(index):
    data = load_data()
    if index < 0 or index >= len(data):
        print("❌ Invalid task number")
        return

    removed = data.pop(index)
    save_data(data)
    print(f"🗑️ Deleted task: {removed['task']}")


def clear_completed():
    data = load_data()
    updated = [task for task in data if not task["done"]]
    save_data(updated)
    print("🧹 Completed tasks cleared")


def show_summary():
    data = load_data()
    total = len(data)
    completed = len([t for t in data if t["done"]])
    pending = total - completed

    print("\n📊 Daily Summary")
    print(f"Total Tasks     : {total}")
    print(f"Completed Tasks : {completed}")
    print(f"Pending Tasks   : {pending}\n")


def main():
    while True:
        print("\n🛠️ Developer Productivity Tracker")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Clear Completed Tasks")
        print("6. Show Daily Summary")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            task = input("Enter task: ").strip()
            priority = input("Priority (low / medium / high): ").strip().lower()
            if priority not in ["low", "medium", "high"]:
                print("❌ Invalid priority. Defaulting to 'medium'.")
                priority = "medium"
            add_task(task, priority)

        elif choice == "2":
            list_tasks()

        elif choice == "3":
            list_tasks()
            try:
                idx = int(input("Task number to mark done: ")) - 1
                mark_done(idx)
            except ValueError:
                print("❌ Please enter a valid number")

        elif choice == "4":
            list_tasks()
            try:
                idx = int(input("Task number to delete: ")) - 1
                delete_task(idx)
            except ValueError:
                print("❌ Please enter a valid number")

        elif choice == "5":
            clear_completed()

        elif choice == "6":
            show_summary()

        elif choice == "7":
            print("👋 Goodbye! Stay productive.")
            break

        else:
            print("❌ Invalid option. Please try again.")


if __name__ == "__main__":
    main()
