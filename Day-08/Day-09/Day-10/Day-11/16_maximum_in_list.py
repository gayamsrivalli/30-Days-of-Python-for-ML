def max_list(n):
    if len(n)==1:
        return n[0]
    max = max_list(n[1:])
    if n[0]>max:
        return n[0]
    else:
        return max
print(max_list([1,2,3,4,5]))