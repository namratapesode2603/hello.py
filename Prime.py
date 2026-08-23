def check_prime(n):
    """Check whether a number is prime."""

    if n < 2:
        print(n, "is not a Prime number.")
        return

    for i in range(2, n):
        if n % i == 0:
            print(n, "is not a Prime number.")
            return

    print(n, "is a Prime number.")

n = int(input("Enter the number: "))
check_prime(n)