student = {
    "name":"Rahul",
    "Age": 20,
    "marks": 95
}
try:
    key = input("Enter dictionary key: ")
    print("Value:",student[key])
except KeyError:
    print("Key does not exist")