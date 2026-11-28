from decimal import Decimal, InvalidOperation
from datetime import date
import re

def money(value, positive=False):
    try:
        n=Decimal(str(value))
        if not n.is_finite() or n<0 or (positive and n<=0): raise ValueError()
        n=n.quantize(Decimal('0.01'))
        if positive and n==0: raise ValueError()
        return n
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError('Enter a valid nonnegative amount (positive for budgets).') from None

def integer(value, low, high):
    try:
        n=int(str(value))
        if not low<=n<=high: raise ValueError()
        return n
    except (ValueError, TypeError): raise ValueError(f'Enter a whole number from {low} to {high}.') from None

def nonempty(value):
    if not isinstance(value,str) or not value.strip(): raise ValueError('Text cannot be empty.')
    return value.strip()

def choice(value, options, field_name='option'):
    text = ' '.join(nonempty(value).split())
    mapping = {' '.join(opt.split()).casefold(): opt for opt in options}
    key = text.casefold()
    if key not in mapping:
        raise ValueError(f'Invalid {field_name}: {value}')
    return mapping[key]

def developer(data):
    if not isinstance(data,dict): raise ValueError('Invalid developer configuration.')
    data=dict(data)
    for k in ('developer_name','github_username','email'):
        try: data[k]=nonempty(data.get(k))
        except ValueError: raise ValueError(f'Missing or invalid developer field: {k}') from None
    if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',data['email']): raise ValueError('Invalid developer email.')
    return data

def expense_date(value, month):
    d=date.fromisoformat(value)
    if d.strftime('%Y-%m')!=month: raise ValueError('Expense date must match budget month.')
    return d.isoformat()
