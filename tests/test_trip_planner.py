import pytest
from dataclasses import replace

def test_confirm_cancel(planner,trip,store):
    planner.propose(trip); planner.confirm(); planner.modify(travellers=1,days=1,nights=0,budget=20000,destination='Lahore'); assert planner.draft!=trip; planner.cancel(); assert planner.draft==trip; assert len(store.load('data/trips.json',[]))==1
@pytest.mark.parametrize('kw',[{'travellers':51},{'days':0},{'nights':3},{'budget':0},{'travellers':'abc'},{'nights':-1}])
def test_invalid(trip,kw):
    with pytest.raises(ValueError): replace(trip,**kw)
def test_destination(planner,trip):
    with pytest.raises(ValueError): planner.evaluate(replace(trip,destination='Unknown'))
