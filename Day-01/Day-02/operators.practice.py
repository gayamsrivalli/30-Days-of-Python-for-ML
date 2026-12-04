print("\n--- ARITHMETIC OPERATORS ---")
a = 10
b = 3
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)
print("\n--- ASSIGNMENT OPERATORS ---")
x = 20
print("Initial value:", x)
x += 5
print("After +=:", x)
x -= 3
print("After -=:", x)
x *= 2
print("After *=:", x)
x /= 4
print("After /=:", x)
x //= 2
print("After //=:", x)
x %= 3
print("After %=:", x)
x **= 2
print("After **=:", x)
print("\n--- COMPARISON OPERATORS ---")
a = 10
b = 5
print("Equal:", a == b)
print("Not Equal:", a != b)
print("Greater than:", a > b)
print("Less than:", a < b)
print("Greater than or equal:", a >= b)
print("Less than or equal:", a <= b)
print("\n--- LOGICAL OPERATORS ---")
age = 20
print("AND:", age >= 18 and age <= 60)
print("OR:", age < 18 or age > 60)
print("NOT:", not(age >= 18))
print("\n--- BITWISE OPERATORS ---")
a = 5
b = 3
print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Bitwise NOT:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)
print("\n--- MEMBERSHIP OPERATORS ---")
languages = ["Python", "Java", "C++"]
print("Python exists:", "Python" in languages)
print("JavaScript exists:", "JavaScript" in languages)
print("JavaScript not exists:", "JavaScript" not in languages)
print("\n--- IDENTITY OPERATORS ---")
list1 = [10, 20, 30]
list2 = list1
list3 = [10, 20, 30]
print("list1 is list2:", list1 is list2)
print("list1 is list3:", list1 is list3)
print("list1 is not list3:", list1 is not list3)
print("\n--- OPERATOR PRECEDENCE ---")
result1 = 10 + 5 * 2
result2 = (10 + 5) * 2
result3 = 2 ** 3 + 5
result4 = 20 - 4 ** 2 + 10
print("Result 1:", result1)
print("Result 2:", result2)
print("Result 3:", result3)
print("Result 4:", result4)
print("\n--- STUDENT MARKS CALCULATOR ---")
name = input("Enter student name: ")
m1 = float(input("Enter Maths marks: "))
m2 = float(input("Enter Science marks: "))
m3 = float(input("Enter Python marks: "))
total = m1 + m2 + m3
average = total / 3
passed = m1 >= 35 and m2 >= 35 and m3 >= 35
print("\n--- STUDENT REPORT ---")
print(f"Name: {name}")
print(f"Total Marks: {total}")
print(f"Average Marks: {average:.2f}")
print(f"Passed all subjects: {passed}")
print("\nAll Python operators demonstrated!")
