# Demonstrating print() with end and sep
print("Python", end=" | ")
print("starts", end=" | ")
print("here")

print("A", "B", "C", sep=" -> ")

# Hexadecimal and octal numbers in 0x and 0o format
value = 255
print("Hexadecimal:", format(value, "#x"))
print("Octal:", format(value, "#o"))

# Right binding of multiple exponents
print("2 ** 3 ** 2 =", 2 ** 3 ** 2)
print("This is evaluated as 2 ** (3 ** 2)")

# Operator precedence and subexpressions
print("2 + 3 * 4 =", 2 + 3 * 4)
print("(2 + 3) * 4 =", (2 + 3) * 4)
print("2 + 3 * 4 ** 2 =", 2 + 3 * 4 ** 2)
print("(2 + 3) * (4 ** 2) =", (2 + 3) * (4 ** 2))
