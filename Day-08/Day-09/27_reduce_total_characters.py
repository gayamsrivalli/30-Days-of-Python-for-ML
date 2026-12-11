from functools import reduce
words = ['java',"python","html","css"]
result = reduce(lambda x,y:x+len(y),words,0)
print(result)