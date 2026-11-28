from decimal import Decimal as D
from utils.calculations import rounded,rooms
class TripCostCalculator:
    category={'Budget':D('.8'),'Standard':D('1'),'Premium':D('1.5')}
    transport={'Bus':D('1'),'Car':D('1.5'),'Flight':D('3')}
    accommodation={'Guesthouse':D('.7'),'Hotel':D('1'),'Resort':D('2')}
    def calculate(self,t,d):
        if t.category not in d.travel_categories or t.transport not in d.transport_options or t.accommodation not in d.accommodation_options: raise ValueError('Unsupported destination option')
        f=self.category[t.category]; n=rooms(t.travellers,d.capacity)
        departure_factor=D('0.5') if t.departure.casefold()==d.name.casefold() else D('1')
        costs={'transportation':D(str(d.transport))*t.travellers*self.transport[t.transport]*f*departure_factor,'accommodation':D(str(d.room))*n*t.nights*self.accommodation[t.accommodation]*f,'food':D(str(d.food))*t.travellers*t.days*f,'activities':D(str(d.activities))*t.travellers*t.days*f,'miscellaneous':D(str(d.misc))*t.travellers*t.days*f}
        costs={k:rounded(v) for k,v in costs.items()}; costs['emergency']=rounded(sum(costs.values())*D('.10'))
        total=sum(costs.values()); return dict(costs,rooms=n,total=total,per_person=rounded(total/t.travellers),balance=t.budget-total)
