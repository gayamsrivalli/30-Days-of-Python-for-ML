from functools import reduce
from math import gcd
numbers = [12,18,24]
result = reduce(gcd,numbers)
print(result)