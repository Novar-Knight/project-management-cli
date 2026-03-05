from Classes.base import Base

class Task(Base):
    def __init__(self, title, assigned_to=None):
        super().__init__()
        self._title = title
        self._status = "Pending"
        self.assigned_to = assigned_to

    @property
    def title(self):
        return self._title

    @property
    def status(self):
        return self._status

    def complete(self):
        self._status = "Completed"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to
        }

    @classmethod
    def from_dict(cls, data):
        task = cls(data["title"], data["assigned_to"])
        task._id = data["id"]
        task._status = data["status"]
        return task

    def __str__(self):
        return f"{self.title} | {self.status}"
    