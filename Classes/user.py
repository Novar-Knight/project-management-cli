from Classes.base import Base
from Classes.project import Project

class Person(Base):
    def __init__(self, name, email):
        super().__init__()
        self._name = name
        self._email = email

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email


class User(Person):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []

    def add_project(self, project):
        self.projects.append(project)

    def get_project(self, title):
        for project in self.projects:
            if project.title == title:
                return project
        return None

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [p.to_dict() for p in self.projects]
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(data["name"], data["email"])
        user._id = data["id"]
        user.projects = [Project.from_dict(p) for p in data["projects"]]
        return user

    def __str__(self):
        return f"{self.name} ({len(self.projects)} projects)"