import uuid

class Base:
    def __init__(self):
        self._id = str(uuid.uuid4())

    @property
    def id(self):
        return self._id