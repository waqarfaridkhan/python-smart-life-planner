import pytest
from dataclasses import replace
@pytest.mark.parametrize('budget,status',[(37949,'Over Budget'),(37950,'Exactly Within Budget'),(37951,'Within Budget'),(34500,'Over Budget')])
def test_boundary(planner,trip,budget,status): assert planner.evaluate(replace(trip,budget=budget))['status']==status
