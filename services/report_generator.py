from dataclasses import asdict
class ReportGenerator:
    def trip(self,planner):
        if planner.confirmed is None or planner.draft!=planner.confirmed: raise ValueError('Confirm the trip before reporting')
        t=planner.confirmed
        return {'title':'Pakistan Trip Plan','details':asdict(t),'summary':planner.evaluate(t),'itinerary':planner.itinerary(t)}
    def budget(self,manager):
        if not manager.confirmed: raise ValueError('Confirm the budget before reporting')
        b=manager.budget
        return {'title':'Monthly Financial Report','details':{'month':b.month,'type':b.type,'available budget':b.amount},'summary':manager.summary()}
