from typing import List
from models import Task


class InMemoryStorage:
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add(self, task: Task):
        self.tasks.append(task)
        self.next_id += 1

    def delete(self, task_id: int):
        self.tasks = [t for t in self.tasks if t.id != task_id]

    def get_all(self) -> List[Task]:
        return self.tasks

    def find_by_id(self, task_id: int):
        return next((t for t in self.tasks if t.id == task_id), None)
