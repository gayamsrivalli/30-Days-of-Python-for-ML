words = ['python','java','c','c++','programming']
result = filter(lambda x:len(x)>5,words)
print(list(result))