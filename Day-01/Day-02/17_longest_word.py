a = input("Enter a string: ")
s = a.split()
l = ""
for word in s:
    if len(word)>len(l):
        l=word
print("Longest word:",l)
