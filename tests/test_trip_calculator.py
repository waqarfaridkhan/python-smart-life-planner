from dataclasses import replace
from decimal import Decimal

def test_costs(planner,trip):
    c=planner.evaluate(trip)
    assert c['transportation']==7500 and c['rooms']==2 and c['accommodation']==9000 and c['food']==9000
    assert c['activities']==6000 and c['miscellaneous']==3000 and c['emergency']==3450 and c['total']==37950 and c['per_person']==12650

def test_zero_nights(planner,trip): assert planner.evaluate(replace(trip,nights=0))['accommodation']==0
