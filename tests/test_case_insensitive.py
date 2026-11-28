import pytest
from models.trip import Trip
from models.budget import Budget
from models.expense import Expense
from services.trip_optimizer import TripOptimizer

@pytest.mark.parametrize('destination,category,transport,hotel,preference',[
 ('murree','budget','bus','guesthouse','mountains'),
 ('MURREE','BUDGET','BUS','GUESTHOUSE','MOUNTAINS'),
 (' Murree ',' BuDgEt ',' bUs ',' GuestHouse ',' Mountains '),
])
def test_trip_case(planner,destination,category,transport,hotel,preference):
    t=Trip(100000,4,destination,'Lahore',3,2,category,transport,hotel,preference)
    result=planner.propose(t)
    assert planner.draft.destination=='Murree'
    assert planner.draft.category=='Budget'
    assert result==planner.evaluate(Trip(100000,4,'Murree','Lahore',3,2,'Budget','Bus','Guesthouse','Mountains'))
    planner.modify(destination='mURRee',budget=40000)
    assert all(c['balance']>=0 for _,_,c in TripOptimizer(planner).optimize(planner.draft)['alternatives'])
    assert planner.confirm().destination=='Murree'

@pytest.mark.parametrize('name',['home & kitchen','HOME & KITCHEN',' Home & Kitchen '])
def test_budget_type_case(name):
    assert Budget(10000,'2026-11',name).type=='Home & Kitchen'

def test_category_case(manager):
    manager.category('grocery',500)
    assert manager.budget.planned['Grocery']==500
    e=Expense('GROCERY',100,'Test','2026-11-01')
    manager.record(e)
    assert manager.summary()['categories']['Grocery']['actual']==100
    with pytest.raises(ValueError): manager.category('gRoCeRy',new=True)
    manager.delete(e.id)
    manager.remove_category('grocery')
    assert 'Grocery' not in manager.budget.planned
