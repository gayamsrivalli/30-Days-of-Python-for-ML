text = input("Enter a sentence: ")

words = text.split()

result = []

for word in words:
    reversed_word = word[::-1]
    result.append(reversed_word)

output = " ".join(result)

print("Reversed sentence:", output)