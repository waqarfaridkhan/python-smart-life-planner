import pytest
from models.expense import Expense
from models.budget import Budget
from services.budget_manager import MonthlyBudgetManager

def test_expenses(manager):
    manager.category('Grocery',2000); e=Expense('Grocery',3000,'Food','2026-11-01'); manager.record(e); s=manager.summary(); assert s['total_actual']==3000 and s['balance']==7000 and s['savings_percentage']==70 and s['overspending']==['Grocery']; manager.record(Expense('Grocery',10000,'Food','2026-11-01',e.id),True); assert manager.summary()['savings']==0; manager.delete(e.id); assert manager.summary()['total_actual']==0

def test_custom(manager,store):
    manager.category('Custom',11000,True); assert manager.summary()['unallocated']==-1000
    with pytest.raises(ValueError): manager.category('custom',0,True)
    manager.confirm(); assert MonthlyBudgetManager.load(store,0).summary()['unallocated']==-1000

def test_ids(manager):
    e=Expense('Grocery',1,'Food','2026-11-01'); manager.record(e)
    with pytest.raises(ValueError): manager.record(e)
    with pytest.raises(ValueError): manager.delete('missing')
    with pytest.raises(ValueError): manager.record(Expense('Grocery',1,'Food','2026-11-01'),True)
@pytest.mark.parametrize('amount',[0,-1,'abc'])
def test_invalid_budget(amount):
    with pytest.raises(ValueError): Budget(amount,'2026-11','Home & Kitchen')
