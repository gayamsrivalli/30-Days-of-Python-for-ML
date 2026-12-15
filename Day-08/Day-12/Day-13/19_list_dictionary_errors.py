numbers = [10, 20, 30, 40]
student = {
    "name": "Rahul",
    "age": 20
}
try:
    index = int(input("Enter list index: "))
    print("List element:", numbers[index])
except IndexError:
    print("Invalid list index")
except ValueError:
    print("Enter an integer index")
try:
    key = input("Enter dictionary key: ")
    print("Dictionary value:", student[key])
except KeyError:
    print("Dictionary key does not exist")