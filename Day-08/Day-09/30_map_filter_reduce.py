from functools import reduce
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
squares = map(lambda x: x**2, numbers)
greater = filter(lambda x: x > 50, squares)
result = reduce(lambda x, y: x + y, greater)
print(result)