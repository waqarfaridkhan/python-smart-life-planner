from dataclasses import asdict,replace
from models.destination import Destination
from models.trip import Trip
from utils.validators import choice
from services.trip_calculator import TripCostCalculator
from services.feasibility_checker import TripFeasibilityChecker
class TripPlanner:
    def __init__(self,store):
        self.store=store; self.destinations={}; self.confirmed=None; self.draft=None
        for item in store.load('data/destinations.json',[]):
            try:
                d=Destination(**item); self.destinations[d.name]=d
            except (TypeError,ValueError) as e: print('Skipped invalid destination:',e)
        self.calculator=TripCostCalculator()
    def evaluate(self,t):
        matches={name.casefold(): name for name in self.destinations}
        destination=matches.get(t.destination.casefold())
        if destination is None: raise ValueError('Unknown destination')
        if destination!=t.destination: t=replace(t,destination=destination)
        c=self.calculator.calculate(t,self.destinations[destination]); c['status']=TripFeasibilityChecker.classify(c['balance']); return c
    def propose(self,t):
        t=replace(t,destination=choice(t.destination,self.destinations,"destination"))
        result=self.evaluate(t); self.draft=t; return result
    def modify(self,**changes):
        if self.draft is None and self.confirmed is None: raise ValueError('Create a trip first')
        return self.propose(replace(self.draft or self.confirmed,**changes))
    def load_saved(self,index):
        records=self.store.load('data/trips.json',[])
        if not isinstance(index,int) or not 0<=index<len(records):
            raise ValueError('Invalid saved trip number')
        try:
            return self.propose(Trip(**records[index]))
        except (TypeError,ValueError) as e:
            raise ValueError('Invalid saved trip') from e
    def cancel(self): self.draft=self.confirmed
    def confirm(self):
        if self.draft is None: raise ValueError('No trip to confirm')
        self.store.append('data/trips.json',asdict(self.draft)); self.confirmed=self.draft; return self.confirmed
    def itinerary(self,t):
        result=[]
        for day in range(1,t.days+1):
            parts=[]
            if day==1: parts.append(f'Depart {t.departure}, travel to {t.destination}')
            parts.append(f'Explore {t.destination}: local sightseeing and activities')
            if day<=t.nights: parts.append(f'Overnight at {t.accommodation}')
            if day==t.days: parts.append(f'Return to {t.departure}' if day>t.nights else f'Return next morning to {t.departure}')
            result.append(f'Day {day}: '+ '; '.join(parts))
        return result
