text = input("Enter a sentence: ")
char_count = len(text)
word_count = len(text.split())
vowel_count = 0
digit_count = 0
for ch in text:
    ch = ch.lower()

    if ch in "aeiou":
        vowel_count +=1
    if ch.isdigit():
        digit_count +=1

print("\n----- STRING ANALYSIS -----")
print(f"Total characters: {char_count}")
print(f"Total words: {word_count}")
print(f"Total vowels: {vowel_count}")
print(f"Total digits: {digit_count}")
