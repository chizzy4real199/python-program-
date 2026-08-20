x = float(input("Enter x: "))

result = 1
factorial = 1
power = 1

for i in range(1, 11):
    power *= x
    factorial *= i
    result += power / factorial

print(f"Estimated value of e^{x} = {result}")
