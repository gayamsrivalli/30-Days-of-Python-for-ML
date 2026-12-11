numbers = [1, 2, 3, 4, 5, 6, 7,8]
square = list(map(lambda x: x**2, numbers))
print("Squares:", square)
greater = list(filter(lambda x: x > 50, square))
print("Greater than 50:", greater)