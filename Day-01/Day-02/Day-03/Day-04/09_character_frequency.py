s = input("Enter a string: ")
frequency = {}
for ch in s:
    if ch in frequency:
        frequency[ch]+=1
    else:
        frequency[ch]=1
print("Character frequency:",frequency)