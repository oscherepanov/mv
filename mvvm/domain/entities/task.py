class Task:
    def __init__(self, id: int, title: str, description: str = ""):
        self.id = id
        self.title = title
        self.description = description

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        return cls(
            id=data['id'],
            title=data['title'],
            description=data.get('description', '')
        )

    def __str__(self):
        return f"{self.id}: {self.title}, {self.description}"
