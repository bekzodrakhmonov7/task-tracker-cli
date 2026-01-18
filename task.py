class Task:
    def __init__(self, id, description, created_at):
        self.id = id
        self.description = description
        self.status = "todo"
        self.created_at = created_at
        self.updated_at = None

    def describe(self):
        task_desc = {
            "id": self.id,
            "description": self.description,
            "status": self.status,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at,
        }
        return task_desc
