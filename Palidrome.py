# 2. Palindrome Number

def palindrome(n):
    """Check whether a number is a palindrome."""

    original = str(n)
    reverse = ""

    for i in range(len(original) - 1, -1, -1):
        reverse = reverse + original[i]

    if original == reverse:
        print("Palindrome Number")
    else:
        print("Not a Palindrome Number")


n = int(input("Enter the Number: "))
palindrome(n)