from functools import reduce
numbers = [1, 2, 3, 4]
result = reduce(lambda x, y:x if x < y else y, numbers)
print(result)