from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Task:
    id: int
    title: str
    description: str
    status: str = "Pending"
    created_at: str = datetime.now().isoformat()

    def to_dict(self):
        return asdict(self)