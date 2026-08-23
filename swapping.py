def swap_numbers(a, b):
    """Swap the values of two numbers."""

    a, b = b, a

    print("After swapping:")
    print("a =", a)
    print("b =", b)


a = 10
b = 20

print("Before swapping:")
print("a =", a)
print("b =", b)

swap_numbers(a, b)