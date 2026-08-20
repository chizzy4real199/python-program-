def bubbleSort(lst):
    n = len(lst)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if lst[j] > lst[j + 1]:
                # Swap
                lst[j], lst[j + 1] = lst[j + 1], lst[j]

    return lst


numbers = []

size = int(input("How many numbers do you want to sort? "))

for i in range(size):
    num = int(input(f"Enter number {i + 1}: "))
    numbers.append(num)

print("Original List:", numbers)

bubbleSort(numbers)

print("Sorted List:", numbers)