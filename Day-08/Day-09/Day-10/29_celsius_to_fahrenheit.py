celsius = [0, 10, 20, 30, 40]
fahrenheit = [round((c * 9/5) + 32, 1) for c in celsius]
print(fahrenheit)