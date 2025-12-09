class Task:
    def __init__(self, id, title, description=""):
        self.id = id
        self.title = title
        self.description = description

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data['id'],
            title=data['title'],
            description=data['description']
        )

    def __str__(self):
        return f'{self.id}, {self.title}, {self.description}'

    def __eq__(self, other):
        if not isinstance(other, Task):
            return False
        return self.id == other.id