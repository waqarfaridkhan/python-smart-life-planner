import pytest
from pathlib import Path
from utils.data_manager import DataManager,ROOT
from services.trip_planner import TripPlanner
from models.trip import Trip
from models.budget import Budget
from services.budget_manager import MonthlyBudgetManager
@pytest.fixture
def store(tmp_path):
    s=DataManager(tmp_path); s.save('data/destinations.json',DataManager().load('data/destinations.json',[])); s.save('config/developer.json',dict(developer_name='Test Developer',github_username='test-user',email='test@example.com')); return s
@pytest.fixture
def planner(store): return TripPlanner(store)
@pytest.fixture
def trip(): return Trip(100000,3,'Murree','Lahore',2,1)
@pytest.fixture
def manager(store): return MonthlyBudgetManager(store,Budget(10000,'2026-11','Home & Kitchen'))
