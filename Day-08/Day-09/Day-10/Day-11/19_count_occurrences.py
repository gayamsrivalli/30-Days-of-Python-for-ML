def count(n,target):
    if len(n)==0:
        return 0
    if n[0]==target:
        return 1+count(n[1:],target)
    else:
        return count(n[1:],target)
result = count([1,2,3,2,4,2,5],2)
print("Occurences:",result)
