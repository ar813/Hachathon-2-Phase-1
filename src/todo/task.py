from dataclasses import dataclass

@dataclass
class Task:
    """Represents a single todo item."""
    task_id: int
    title: str
    description: str
    status: str = "Incomplete"
