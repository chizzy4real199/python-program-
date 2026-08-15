def fahrenheit(c):
    return (9 / 5) * c + 32

print("Celsius\tFahrenheit")
print("----------------------")

for c in range(0, 101):
    print(f"{c}\t\t{fahrenheit(c):.1f}")