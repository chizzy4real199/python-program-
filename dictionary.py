import random

data = {}

for i in range(1, 21):
    data[i] = random.randint(1, 99)

print("Dictionary:")
print(data)

values = list(data.values())

duplicates = []

for value in values:
    if values.count(value) > 1 and value not in duplicates:
        duplicates.append(value)

if duplicates:
    print("\nDuplicate values found:")
    print(duplicates)
else:
    print("\nNo duplicate values found.")
    