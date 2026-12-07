ch = input("Enter a character: ")
if len(ch)!=1:
    print("not valid")
else:
    if ch.islower() or ch.isupper():
        print("Alphabet")
    elif ch.isdigit():
        print("Digit")
    else:
        print("Special character")