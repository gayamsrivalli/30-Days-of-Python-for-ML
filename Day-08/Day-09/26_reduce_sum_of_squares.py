from functools import reduce
numbers = [1, 2, 3, 4]
result = reduce(lambda x,y:x+y**2, numbers)
print(result)