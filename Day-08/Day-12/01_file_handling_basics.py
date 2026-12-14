with open("sample.txt", "w") as file:
    file.write("Today I learned Python File Handling")

with open("sample.txt", "r") as file:
    print(file.read())