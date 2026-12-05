a = input("Enter a string: ")
ch = input("Enter a character: ")
count=0
for i in a:
    if i==ch:
        count +=1
print(f"Frequency of {ch}: {count}")

