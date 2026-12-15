try:
    file = open("sample1.txt",'r')
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File does not exist")