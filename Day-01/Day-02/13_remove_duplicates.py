a = input("Enter a string: ")
result = ""
for ch in a:
    if ch not in result:
        result +=ch
print("String after removing duplicates:",result)
