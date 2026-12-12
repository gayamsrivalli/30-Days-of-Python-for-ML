text = "programming"
result = []
[result.append(ch) for ch in text if ch not in result]
print(result)