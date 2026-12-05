a = input("Enter a string: ")
empty = ""
count = 0
for ch in a:
    if a.count(ch)>1 and ch not in empty:
        empty += ch
print("Duplicate characters:", ", ".join(empty))