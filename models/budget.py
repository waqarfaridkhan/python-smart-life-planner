from dataclasses import dataclass,field
from datetime import date
from utils.validators import money,choice
CATEGORIES={'Home & Kitchen':('Grocery','Electricity','Gas','Water','Internet','Rent','Kitchen supplies','Medical expenses','Transportation','Emergency savings','Other expenses'),'Personal Finance':('Cosmetics and personal care','Fitness and gym','Health and medical','Shopping','Clothing','Food and restaurants','Transportation','Education','Entertainment','Investments and savings','Other expenses')}
@dataclass
class Budget:
    amount:object; month:str; type:str; planned:dict=field(default_factory=dict); expenses:list=field(default_factory=list)
    def __post_init__(self):
        self.amount=money(self.amount,True)
        if date.fromisoformat(self.month+'-01').strftime('%Y-%m')!=self.month: raise ValueError('Invalid month')
        self.type=choice(self.type,tuple(CATEGORIES),'budget type')
        self.planned={k:money(v) for k,v in self.planned.items()} if self.planned else dict.fromkeys(CATEGORIES[self.type],money(0))
