from dataclasses import replace
from services.trip_optimizer import TripOptimizer

def test_alternatives(planner,trip):
    r=TripOptimizer(planner).optimize(replace(trip,budget=20000)); assert r['shortage']==17950 and r['alternatives']; assert all(c['total']<=20000 for _,t,c in r['alternatives'])
def test_no_match(planner,trip): assert not TripOptimizer(planner).optimize(replace(trip,budget=1))['alternatives']
