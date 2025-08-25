from pydantic import BaseModel

# Task Model
class Task(BaseModel):
    id: int
    title: str
    description: str
    status: str  # "pending" or "completed"
