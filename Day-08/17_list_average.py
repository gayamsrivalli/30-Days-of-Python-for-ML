def average_list(num):
    total = 0
    for i in num:
        total +=i
    return total/len(num)
result = average_list([10,20,30,40,50])
print(result)