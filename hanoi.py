def towers_of_hanoi(n, source, destination, temporary):
    if n == 1:
        print(f"{source} -> {destination}")
        return

    towers_of_hanoi(n - 1, source, temporary, destination)

    print(f"{source} -> {destination}")

    towers_of_hanoi(n - 1, temporary, destination, source)


n = int(input("Enter the number of disks: "))

print("\nSequence of moves:")
towers_of_hanoi(n, 1, 3, 2)