from math import factorial

rows = int(input("Enter the number of rows: "))

for n in range(rows):
    print(" " * (rows - n), end="")
    for k in range(n + 1):
        value = factorial(n) // (factorial(k) * factorial(n - k))
        print(value, end=" ")
    print()
