def towers_of_hanoi(n, source, destination, temporary):
    # Base case
    if n == 1:
        print(f"{source} -> {destination}")
        return

    # Move n-1 disks from source to temporary
    towers_of_hanoi(n - 1, source, temporary, destination)

    # Move the largest disk
    print(f"{source} -> {destination}")

    # Move n-1 disks from temporary to destination
    towers_of_hanoi(n - 1, temporary, destination, source)


# Main Program
n = int(input("Enter the number of disks: "))

print("\nSequence of moves:")
towers_of_hanoi(n, 1, 3, 2)