# Request two numbers from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

sum_result = num1 + num2
product = num1 * num2
difference = num1 - num2

print("Sum =", sum_result)
print("Product =", product)
print("Difference =", difference)

if num2 != 0:
    quotient = num1 / num2
    print("Quotient =", quotient)
else:
    print("Quotient = Undefined (cannot divide by zero)")