from Classes.base import Base
from Classes.task import Task

class Project(Base):
    def __init__(self, title, description="", due_date=None):
        super().__init__()
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def get_task(self, title):
        for task in self.tasks:
            if task.title == title:
                return task
        return None

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [t.to_dict() for t in self.tasks]
        }

    @classmethod
    def from_dict(cls, data):
        project = cls(data["title"], data["description"], data["due_date"])
        project._id = data["id"]
        project.tasks = [Task.from_dict(t) for t in data["tasks"]]
        return project

    def __str__(self):
        return f"{self.title} ({len(self.tasks)} tasks)"