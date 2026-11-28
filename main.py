from dataclasses import fields
from pprint import pprint
from models.trip import Trip
from models.budget import Budget,CATEGORIES
from models.expense import Expense
from services.trip_planner import TripPlanner
from services.trip_optimizer import TripOptimizer
from services.budget_manager import MonthlyBudgetManager
from pdf.pdf_generator import PDFReportGenerator
from utils.data_manager import DataManager
from utils.validators import integer

def ask_trip():
    return Trip(input('Budget PKR: '),input('Travellers: '),input('Destination: '),input('Departure city: '),input('Days: '),input('Nights: '),input('Category (Budget/Standard/Premium): '),input('Transport (Bus/Car/Flight): '),input('Accommodation (Guesthouse/Hotel/Resort): '),input('Preference (Any/Mountains/Historical Places/Lakes & Nature): '))
class SmartLifePlanner:
    def __init__(self):
        self.store=DataManager(); self.planner=TripPlanner(self.store); self.pdf=PDFReportGenerator(self.store); self.manager=None
    def trips(self):
        p=self.planner
        while True:
            print('\nTrip Planner: 1 New | 2 Modify | 3 Review | 4 Alternatives | 5 Confirm & PDF | 6 Cancel | 7 Load saved | 0 Back')
            try:
                op=input('Choice: ').strip()
                if op=='0': p.cancel(); return
                if op=='1':
                    print('Destinations:', ', '.join(p.destinations)); pprint(p.propose(ask_trip()))
                elif op=='2':
                    changes={}
                    for f in fields(Trip):
                        val=input(f'{f.name} (blank to retain): ').strip()
                        if val: changes[f.name]=val
                    pprint(p.modify(**changes))
                elif op=='3':
                    if p.draft is None: raise ValueError('Create a trip first')
                    pprint(p.draft); pprint(p.evaluate(p.draft)); print('\n'.join(p.itinerary(p.draft)))
                elif op=='4':
                    if p.draft is None: raise ValueError('Create a trip first')
                    result=TripOptimizer(p).optimize(p.draft); alternatives=result.pop('alternatives'); pprint(result)
                    for i,(reason,t,c) in enumerate(alternatives,1): print(i,reason,t,'Total:',c['total'],'Remaining:',c['balance'])
                    if not alternatives: print('No affordable single-strategy alternative found.')
                    if alternatives:
                        choice=input('Select alternative number, or Enter to retain: ')
                        if choice: pprint(p.propose(alternatives[integer(choice,1,len(alternatives))-1][1]))
                elif op=='5':
                    if p.draft is None: raise ValueError('Create a trip first')
                    pprint(p.evaluate(p.draft))
                    if input('Confirm plan? (y/n): ').strip().casefold()=='y': p.confirm(); print(self.pdf.generate(self.pdf.trip(p)))
                elif op=='6': p.cancel(); print('Draft cancelled.')
                elif op=='7':
                    records=self.store.load('data/trips.json',[])
                    for i,r in enumerate(records,1): print(i,r)
                    idx=integer(input('Record number: '),1,len(records))-1
                    pprint(p.load_saved(idx))
                else: print('Invalid choice')
            except (ValueError,OSError,TypeError) as e: print('Error:',e)
    def budgets(self):
        while True:
            print('\nBudget Manager: 1 New | 2 Load | 3 Set planned | 4 Add category | 5 Remove category | 6 Record expense | 7 Update expense | 8 Delete expense | 9 Review | 10 Confirm & PDF | 0 Back')
            try:
                op=input('Choice: ').strip()
                if op=='0': return
                if op=='1':
                    self.manager=MonthlyBudgetManager(self.store,Budget(input('Available PKR: '),input('Month YYYY-MM: '),input('Type (Home & Kitchen/Personal Finance): '))); continue
                if op=='2':
                    for i,r in enumerate(self.store.load('data/budgets.json',[]),1): print(i,r.get('month') if isinstance(r,dict) else 'Invalid record')
                    self.manager=MonthlyBudgetManager.load(self.store,int(input('Record number: '))-1); continue
                m=self.manager
                if m is None: raise ValueError('Create or load a budget first')
                if op in ('3','4'): print(list(m.budget.planned)); m.category(input('Category: '),input('Planned PKR: '),new=op=='4')
                elif op=='5': m.remove_category(input('Category: '))
                elif op in ('6','7'):
                    kw={'id':input('Expense ID: ')} if op=='7' else {}; print(list(m.budget.planned)); m.record(Expense(input('Category: '),input('Amount: '),input('Description: '),input('Date YYYY-MM-DD: '),**kw),update=op=='7')
                elif op=='8': m.delete(input('Expense ID: '))
                elif op=='9': pprint(m.grouped()); pprint(m.summary())
                elif op=='10':
                    pprint(m.summary())
                    if input('Confirm budget? (y/n): ').strip().casefold()=='y': m.confirm(); print(self.pdf.generate(self.pdf.budget(m)))
                else: print('Invalid choice')
            except (ValueError,OSError,TypeError) as e: print('Error:',e)
    def run(self):
        while True:
            print('\nSMART LIFE PLANNER\n1 Pakistan Trip Planner\n2 Monthly Budget Manager\n3 View Previous Reports\n4 Developer Information\n5 Exit')
            op=input('Choice: ').strip()
            if op=='1': self.trips()
            elif op=='2': self.budgets()
            elif op=='3': pprint(self.store.load('data/reports.json',[]))
            elif op=='4': pprint(self.store.load('config/developer.json',{}))
            elif op=='5': return
            else: print('Invalid choice')
if __name__=='__main__':
    try: SmartLifePlanner().run()
    except (EOFError,KeyboardInterrupt): print('\nGoodbye')
