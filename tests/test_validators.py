import pytest
from utils.validators import money,integer,developer
@pytest.mark.parametrize('value',['','abc',-1,'NaN','Infinity'])
def test_money(value):
    with pytest.raises(ValueError): money(value)
def test_email():
    with pytest.raises(ValueError): developer(dict(developer_name='A',github_username='B',email='invalid'))
