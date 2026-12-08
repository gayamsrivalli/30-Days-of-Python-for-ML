num = list(map(int, input("Enter numbers: ").split()))
search = int(input("Enter search element: "))
found=False
for i in num:
    if i==search:
        found=True
        break
if found:
    print("Element found")
else:
    print("Element not found")