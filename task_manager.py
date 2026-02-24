from models import Task
from storage import Storage


class TaskManager:
    def __init__(self):
        self.storage = Storage()
        self.tasks = self.storage.load()

    def _generate_id(self):
        if not self.tasks:
            return 1
        return max(task["id"] for task in self.tasks) + 1

    def add_task(self, title, description):
        new_task = Task(
            id=self._generate_id(),
            title=title,
            description=description
        )
        self.tasks.append(new_task.to_dict())
        self.storage.save(self.tasks)

    def list_tasks(self):
        return self.tasks

    def update_task(self, task_id, status):
        for task in self.tasks:
            if task["id"] == task_id:
                task["status"] = status
                self.storage.save(self.tasks)
                return True
        return False

    def delete_task(self, task_id):
        self.tasks = [task for task in self.tasks if task["id"] != task_id]
        self.storage.save(self.tasks)