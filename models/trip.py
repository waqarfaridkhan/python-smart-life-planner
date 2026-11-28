from dataclasses import dataclass
from utils.validators import money,integer,nonempty,choice
@dataclass(frozen=True)
class Trip:
    budget:object; travellers:int; destination:str; departure:str; days:int; nights:int
    category:str='Standard'; transport:str='Bus'; accommodation:str='Hotel'; preference:str='Any'
    def __post_init__(self):
        object.__setattr__(self,'budget',money(self.budget,True))
        for k,lo,hi in [('travellers',1,50),('days',1,30),('nights',0,30)]:
            object.__setattr__(self,k,integer(getattr(self,k),lo,hi))
        if self.nights>self.days: raise ValueError('Nights cannot exceed days.')
        object.__setattr__(self,'destination',nonempty(self.destination))
        object.__setattr__(self,'departure',nonempty(self.departure))
        object.__setattr__(self,'category',choice(self.category,('Budget','Standard','Premium'),'category'))
        object.__setattr__(self,'transport',choice(self.transport,('Bus','Car','Flight'),'transport'))
        object.__setattr__(self,'accommodation',choice(self.accommodation,('Guesthouse','Hotel','Resort'),'accommodation'))
        object.__setattr__(self,'preference',choice(self.preference,('Any','Mountains','Historical Places','Lakes & Nature'),'preference'))
