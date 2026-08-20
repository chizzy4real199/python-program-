def binarySearch(lst, key):
    low = 0
    high = len(lst) - 1

    while low <= high:
        mid = (low + high) // 2

        if lst[mid] == key:
            return mid
        elif key < lst[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1


numbers = [5, 10, 15, 20, 25, 30, 35, 40]

print("Sorted List:", numbers)

key = int(input("Enter the number to search: "))

result = binarySearch(numbers, key)

if result != -1:
    print(f"{key} found at index {result}.")
else:
    print(f"{key} not found.")