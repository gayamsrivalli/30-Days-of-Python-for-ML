sentence = input("Enter a sentence: ")
split = sentence.split()
freq = {}
for word in split:
    if word in freq:
        freq[word]+=1
    else:
        freq[word]=1
print("frequency:",freq)