# The user will input two numbers.
# Write a program to swap the numbers.

# Take two numbers from users
a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))




# Swap the numbers using temporary variable
temp = a
a = b
b = temp

# Print the swapped values
print("value of a:", a)
print("value of b:", b)


# Python provides a simpler method called tuple unpacking (multiple assignment).
a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))

# Swap without a temporary variable
a, b = b, a

print(f"Value of a: {a}")
print(f"Value of b: {b}")
