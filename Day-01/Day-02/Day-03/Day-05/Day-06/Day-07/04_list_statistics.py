numbers = []
n = int(input("Enter how many numbers: "))
for i in range(n):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)
print(numbers)
numbers.sort(reverse=True)
print("Max:",numbers[0])
numbers.sort()
print("Min:",numbers[0])
sum = sum(numbers)
print("Sum:",sum)
avg = sum/len(numbers)
print("Average:",avg)