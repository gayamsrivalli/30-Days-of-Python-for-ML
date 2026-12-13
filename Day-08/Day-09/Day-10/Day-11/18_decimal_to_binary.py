def dec_to_bin(n):
    if n==0:
        return ""
    return dec_to_bin(n//2)+str(n%2)
num = int(input("Enter a number: "))
if num==0:
    print("Binary: 0")
else:
    result = dec_to_bin(num)
    print("Binary:",result)