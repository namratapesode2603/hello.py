

def odd_even(n):
    """Check whether a number is Odd or Even."""

    if n % 2 == 0:
        print(n, "is Even")
    else:
        print(n, "is Odd")


n = int(input("Enter the number: "))
odd_even(n)