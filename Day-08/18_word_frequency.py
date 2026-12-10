def freq(s):
    s=s.lower()
    words = s.split()
    count = {}
    for word in words:
        if word in count:
            count[word]+=1
        else:
            count[word]=1
    return count
result = freq("Python is easy and python is simple")
print(result)