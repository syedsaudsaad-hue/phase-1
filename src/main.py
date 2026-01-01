from datetime import datetime
from service import TodoService


def parse_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d %H:%M")
    except:
        return None


def main():
    service = TodoService()

    while True:
        print("\n📝 TODO EVOLUTION")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Complete / Incomplete")
        print("4. Delete Task")
        print("5. Search Tasks")
        print("6. Filter by Priority")
        print("7. Sort Tasks")
        print("8. Exit")

        choice = input("Choose: ")

        if choice == "1":
            title = input("Title: ")
            desc = input("Description: ")
            priority = input("Priority (High/Medium/Low): ") or "Medium"
            tags = input("Tags (comma): ").split(",") if input else []
            due_raw = input("Due date (YYYY-MM-DD HH:MM) or blank: ")
            due = parse_date(due_raw) if due_raw else None
            recurrence = input("Recurrence (none/daily/weekly/monthly): ")
            recurrence = None if recurrence == "none" else recurrence
            service.add_task(title, desc, priority, tags, due, recurrence)
            print("✅ Task added")

        elif choice == "2":
            for t in service.list_tasks():
                status = "✅" if t.completed else "❌"
                due = t.due_date.strftime("%Y-%m-%d %H:%M") if t.due_date else "-"
                rec = f" 🔁 {t.recurrence}" if t.recurrence else ""
                print(f"[{t.id}] {t.title} | {t.priority} | {status} | {due}{rec}")

        elif choice == "3":
            task_id = int(input("Task ID: "))
            service.mark_complete(task_id)
            print("✔ Updated")

        elif choice == "4":
            task_id = int(input("Task ID: "))
            service.delete_task(task_id)
            print("🗑 Deleted")

        elif choice == "5":
            key = input("Keyword: ")
            for t in service.search(key):
                print(f"[{t.id}] {t.title}")

        elif choice == "6":
            p = input("Priority (High/Medium/Low): ")
            for t in service.filter_by_priority(p):
                print(f"[{t.id}] {t.title}")

        elif choice == "7":
            print("1. Title  2. Priority  3. Due Date")
            opt = input("Choose: ")
            key = {"1": "title", "2": "priority", "3": "due"}[opt]
            for t in service.sort_by(key):
                print(f"[{t.id}] {t.title}")

        elif choice == "8":
            print("👋 Goodbye!")
            break


if __name__ == "__main__":
    main()



#uv run main.py