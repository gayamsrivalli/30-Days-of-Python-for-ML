numbers = [2, 3, 4, 5, 8, 11, 15, 17, 20]

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

result = filter(is_prime, numbers)

print(list(result))