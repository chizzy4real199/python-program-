
sales = [[0 for col in range(4)] for row in range(5)]

n = int(input("Enter the number of sales slips: "))

for i in range(n):
    salesperson = int(input("Salesperson (1-4): "))
    product = int(input("Product (1-5): "))
    quantity = int(input("Quantity sold: "))

    sales[product - 1][salesperson - 1] += quantity

print("\nSales Summary")

print("Product\tS1\tS2\tS3\tS4\tTotal")

column_totals = [0] * 4

for product in range(5):
    row_total = sum(sales[product])

    print(f"{product+1}\t", end="")

    for salesperson in range(4):
        print(sales[product][salesperson], end="\t")
        column_totals[salesperson] += sales[product][salesperson]

    print(row_total)

print("Total\t", end="")
grand_total = 0

for total in column_totals:
    print(total, end="\t")
    grand_total += total

print(grand_total)