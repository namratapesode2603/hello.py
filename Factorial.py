def factorial(n):
    """Find the factorial of a number."""

    result = 1

    for i in range(1, n + 1):
        result = result * i

    print("Factorial of", n, "is", result)


n = int(input("Enter the Number: "))
factorial(n)