def vowel_count(s):
    s = s.lower()
    count = 0
    for ch in s:
        if ch in "aeiou":
            count+=1
    return count
result = vowel_count("Python Programming")
print(result)