n = int(input("Enter a number: "))

smallest = 9
largest = 0

while n > 0:
    digit = n % 10

    if digit < smallest:
        smallest = digit

    if digit > largest:
        largest = digit

    n = n // 10

print(smallest, largest)