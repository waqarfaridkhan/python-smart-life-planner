from dataclasses import replace
class TripOptimizer:
    def __init__(self,planner): self.planner=planner
    def optimize(self,t):
        cost=self.planner.evaluate(t); candidates={}
        def add(reason,**kw):
            v=replace(t,**kw); c=self.planner.evaluate(v)
            if c['balance']>=0 and v!=t: candidates.setdefault(v,(reason,v,c))
        for n in range(t.travellers-1,0,-1): add('Reduce travellers',travellers=n)
        for days in range(1,t.days+1):
            for nights in range(min(days,t.nights)+1): add('Reduce duration',days=days,nights=nights)
        for name in self.planner.destinations: add('Change destination',destination=name)
        for category in ('Budget','Standard','Premium'):
            for transport in ('Bus','Car','Flight'):
                for accommodation in ('Guesthouse','Hotel','Resort'): add('Adjust preferences',category=category,transport=transport,accommodation=accommodation)
        def rank(item):
            _,v,c=item; d=self.planner.destinations[v.destination]
            return (t.preference=='Any' or d.category==t.preference,v.travellers,v.days,v.nights,c['balance'])
        ranked=sorted(candidates.values(),key=rank,reverse=True)
        return {'minimum_budget':cost['total'],'shortage':max(0,-cost['balance']),'max_travellers':max([v.travellers for reason,v,c in ranked if reason=='Reduce travellers']+([t.travellers] if cost['balance']>=0 else [0])),'alternatives':ranked}
