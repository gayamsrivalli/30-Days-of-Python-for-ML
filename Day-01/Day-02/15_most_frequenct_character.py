a = input("Enter a string: ")
max = 0
freq=""
for ch in a:
    count=a.count(ch)
    if count>max :
        max=count
        freq=ch
print("frequency of character:",freq)
print("Frequency:",max)