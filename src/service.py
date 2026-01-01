from datetime import datetime, timedelta
from models import Task
from storage import InMemoryStorage


class TodoService:
    def __init__(self):
        self.storage = InMemoryStorage()

    def add_task(self, title, description, priority, tags, due_date, recurrence):
        task = Task(
            id=self.storage.next_id,
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence=recurrence,
        )
        self.storage.add(task)

    def list_tasks(self):
        return self.storage.get_all()

    def mark_complete(self, task_id):
        task = self.storage.find_by_id(task_id)
        if task:
            task.completed = not task.completed
            if task.completed and task.recurrence and task.due_date:
                task.completed = False
                if task.recurrence == "daily":
                    task.due_date += timedelta(days=1)
                elif task.recurrence == "weekly":
                    task.due_date += timedelta(weeks=1)
                elif task.recurrence == "monthly":
                    task.due_date += timedelta(days=30)

    def delete_task(self, task_id):
        self.storage.delete(task_id)

    def search(self, keyword):
        return [
            t for t in self.storage.get_all()
            if keyword.lower() in t.title.lower()
            or keyword.lower() in t.description.lower()
        ]

    def filter_by_priority(self, priority):
        return [t for t in self.storage.get_all() if t.priority == priority]

    def sort_by(self, key):
        if key == "title":
            return sorted(self.storage.get_all(), key=lambda t: t.title)
        if key == "priority":
            order = {"High": 1, "Medium": 2, "Low": 3}
            return sorted(self.storage.get_all(), key=lambda t: order[t.priority])
        if key == "due":
            return sorted(
                self.storage.get_all(),
                key=lambda t: t.due_date or datetime.max
            )
