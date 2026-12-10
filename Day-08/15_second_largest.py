def sec_largest(numbers):
    numbers.sort(reverse=True)
    return numbers[1]
result = sec_largest([10,5,15,7,6,50])
print(result)