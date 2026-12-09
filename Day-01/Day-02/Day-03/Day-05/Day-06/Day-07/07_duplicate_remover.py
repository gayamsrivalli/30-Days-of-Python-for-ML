n = int(input("How many numbers?: "))
numbers = []
for i in range(n):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)
nums = set(numbers)
N = list(nums)
N.sort()
print(N)