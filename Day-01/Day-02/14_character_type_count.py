a = input("Enter a string: ")
upper=0
lower=0
digits=0
special=0
for ch in a:
    if ch.isupper():
        upper +=1
    elif ch.islower():
        lower +=1
    elif ch.isdigit():
        digit +=1
    elif not ch.isspace():
        special +=1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Digits:", digits)
print("Special characters:", special)