first = {
    'a':10,
    'b':20
}
second = {
    'c':30,
    'd':40
}
third = {}
third.update(first)
third.update(second)
print(third)