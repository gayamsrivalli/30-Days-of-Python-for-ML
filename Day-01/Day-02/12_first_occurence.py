a = input("Enter a string: ")
ch = input("Enter a character: ")
pos = a.find(ch)
if pos!=-1:
    print("First occurence found at index:",pos)
else:
    print("Character not found")
    