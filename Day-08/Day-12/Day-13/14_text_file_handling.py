try:
    filename = input("Enter filename: ")
    with open(filename,'r') as file:
        content = file.read()
        print("File Content:",content)
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("Permissions denied")
except UnicodeDecodeError:
    print("Unable to decode file content")
except OSError as e:
    print("File error:",e)