a = input("Enter a string: ")
a = a.lower()
a = a.replace(" ","")
reverse = a[::-1]
if a == reverse:
    print("Palindrome")
else:
    print("Not a palindrome")