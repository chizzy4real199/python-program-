import math

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True

print("Prime numbers from 2 to 1000:")

for number in range(2, 1001):
    if is_prime(number):
        print(number, end=" ")