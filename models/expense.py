from dataclasses import dataclass,field
from uuid import uuid4
from utils.validators import money,nonempty
@dataclass
class Expense:
    category:str; amount:object; description:str; date:str; id:str=field(default_factory=lambda:uuid4().hex)
    def __post_init__(self):
        self.amount=money(self.amount); self.description=nonempty(self.description); nonempty(self.id)
