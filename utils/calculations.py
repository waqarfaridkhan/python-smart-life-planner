from decimal import Decimal, ROUND_HALF_UP
from math import ceil

def rounded(n): return Decimal(n).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)
def pkr(n): return f'PKR {Decimal(str(n)):,.2f}'
def rooms(travellers,capacity): return ceil(travellers/capacity)
