from dataclasses import dataclass
from utils.validators import money,integer,nonempty
@dataclass(frozen=True)
class Destination:
    name:str; region:str; category:str; transport:int; room:int; food:int; activities:int; misc:int; capacity:int
    travel_categories:list; transport_options:list; accommodation_options:list
    def __post_init__(self):
        for v in (self.name,self.region,self.category): nonempty(v)
        for v in (self.transport,self.room,self.food,self.activities,self.misc): money(v)
        integer(self.capacity,1,20)
