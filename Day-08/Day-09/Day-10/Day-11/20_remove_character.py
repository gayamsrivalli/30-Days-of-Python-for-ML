def remove_character(s, ch):
    if s == "":
        return ""
    if s[0] == ch:
        return remove_character(s[1:], ch)
    else:
        return s[0] + remove_character(s[1:], ch)

text = input("Enter a string: ")
ch = input("Enter character to remove: ")
result = remove_character(text, ch)
print("String after removing character:", result)
