from collections import Counter,defaultdict,deque
from dataclasses import asdict
from models.budget import Budget
from models.expense import Expense
from utils.validators import money,nonempty,expense_date,choice
from utils.calculations import rounded
class MonthlyBudgetManager:
    def __init__(self,store,budget): self.store=store; self.budget=budget; self.activity=deque(maxlen=10); self.confirmed=False
    def changed(self,msg): self.activity.append(msg); self.confirmed=False
    def category(self,name,amount=0,new=False):
        name=nonempty(name); matches={k.casefold():k for k in self.budget.planned}
        if new and name.casefold() in matches: raise ValueError('Duplicate category')
        if not new: name=choice(name,self.budget.planned,'category')
        self.budget.planned[name]=money(amount); self.changed('Category '+name)
    def remove_category(self,name):
        name=nonempty(name); matches={k.casefold():k for k in self.budget.planned}
        if name.casefold() not in matches: raise ValueError('Unknown category')
        canonical=matches[name.casefold()]
        if any(e.category==canonical for e in self.budget.expenses): raise ValueError('Remove associated expenses first')
        del self.budget.planned[canonical]; self.changed('Removed category')
    def record(self,e,update=False):
        matches={k.casefold():k for k in self.budget.planned}
        e.category=choice(e.category,self.budget.planned,'category')
        expense_date(e.date,self.budget.month); ids={x.id:i for i,x in enumerate(self.budget.expenses)}
        if update:
            if e.id not in ids: raise ValueError('Unknown expense ID')
            self.budget.expenses[ids[e.id]]=e
        else:
            if e.id in ids: raise ValueError('Duplicate expense ID')
            self.budget.expenses.append(e)
        self.changed('Recorded expense')
    def delete(self,id):
        if id not in {e.id for e in self.budget.expenses}: raise ValueError('Unknown expense ID')
        self.budget.expenses[:]=[e for e in self.budget.expenses if e.id!=id]; self.changed('Deleted expense')
    def grouped(self):
        groups=defaultdict(list)
        for e in self.budget.expenses: groups[e.category].append(e)
        return dict(groups)
    def summary(self):
        b=self.budget; actual=Counter()
        for e in b.expenses: actual[e.category]+=e.amount
        rows={k:{'planned':v,'actual':actual[k],'difference':v-actual[k]} for k,v in b.planned.items()}
        p=sum(b.planned.values()); a=sum(actual.values()); balance=b.amount-a; savings=max(0,balance)
        return dict(categories=rows,total_planned=p,total_actual=a,balance=balance,savings=savings,savings_percentage=rounded(savings/b.amount*100),overspending=[k for k,v in rows.items() if v['difference']<0],overall_overspending=max(0,-balance),unallocated=b.amount-p)
    def confirm(self):
        self.store.append('data/budgets.json',asdict(self.budget)); self.confirmed=True
    @classmethod
    def load(cls,store,index):
        records=store.load('data/budgets.json',[])
        if not 0<=index<len(records): raise ValueError('Invalid saved budget')
        try:
            raw=dict(records[index]); expenses=raw.pop('expenses'); b=Budget(**raw); m=cls(store,b)
            for e in expenses: m.record(Expense(**e))
            m.confirmed=True; return m
        except (TypeError,KeyError,ValueError) as e: raise ValueError('Invalid saved budget record') from e
