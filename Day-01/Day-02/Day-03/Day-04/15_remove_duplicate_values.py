dict = {
    'a':10,'b':20,'c':10,'d':30,'e':20
}
unique ={}
for key,value in dict.items():
    if value not in unique:
        unique[key] = value
print(unique)