def sum_list(n):
    if len(n)==0:
        return 0
    return n[0]+sum_list(n[1:])
print(sum_list([1,2,3,4,5]))