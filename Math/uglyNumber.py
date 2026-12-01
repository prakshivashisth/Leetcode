
def isUgly(n):
    # Ugly numbers must be positive
    if n <= 0:
        return False

    # Remove all factors of 2
    while n % 2 == 0:
        n //= 2

    # Remove all factors of 3
    while n % 3 == 0:
        n //= 3

    # Remove all factors of 5
    while n % 5 == 0:
        n //= 5

    # If nothing except 2, 3, 5 was present, n becomes 1
    return n == 1


# Taking input
n = int(input("Enter a number: "))

# Calling the function
result = isUgly(n)

# Printing output
print(result)
