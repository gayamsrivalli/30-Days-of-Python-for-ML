ch = input("Enter a character: ")
if len(ch) != 1:
    print("Please enter only one character")
elif not ch.isalpha():
    print("Not an alphabet")
elif ch.lower() in "aeiou":
    print("Vowel")
else:
    print("Consonant")