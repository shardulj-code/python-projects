# ============================================================
#        FUNCTIONS — Arguments + Recursion
# ============================================================


# ── 1. BASIC FUNCTION with ARGUMENTS ────────────────────────
# Simple greeting — positional arguments

def greet(name, city):
    print(f"Hello {name}! You are from {city}.")

greet("Thor", "Pune")


# ── 2. DEFAULT ARGUMENT ──────────────────────────────────────
# If no marks passed, default is 0

def student_result(name, marks=0):
    if marks >= 35:
        print(f"  {name} — Marks: {marks} — PASS")
    else:
        print(f"  {name} — Marks: {marks} — FAIL")

print("\n--- Student Result ---")
student_result("Aman", 78)
student_result("Priya")          # uses default marks=0


# ── 3. KEYWORD ARGUMENT ─────────────────────────────────────
# Order doesn't matter when using keyword

def profile(name, age, branch):
    print(f"  Name: {name} | Age: {age} | Branch: {branch}")

print("\n--- Profile ---")
profile(age=18, branch="CSE", name="Thor")


# ── 4. *args — VARIABLE POSITIONAL ARGUMENTS ────────────────
# Accepts any number of marks

def total_marks(*marks):
    total = sum(marks)
    print(f"  Subjects: {marks}")
    print(f"  Total   : {total}")
    print(f"  Average : {total / len(marks):.2f}")

print("\n--- Total Marks ---")
total_marks(88, 92, 76, 85, 90)


# ── 5. **kwargs — VARIABLE KEYWORD ARGUMENTS ────────────────
# Accepts any number of named subjects

def subject_marks(**subjects):
    print("  Subject-wise Marks:")
    for sub, marks in subjects.items():
        print(f"    {sub}: {marks}")

print("\n--- Subject Marks ---")
subject_marks(Maths=91, Physics=85, Chemistry=78, English=88)


# ── 6. RETURN VALUE ──────────────────────────────────────────

def rectangle(length, width):
    area      = length * width
    perimeter = 2 * (length + width)
    return area, perimeter             # returns a tuple

print("\n--- Rectangle ---")
a, p = rectangle(10, 5)
print(f"  Area: {a}  |  Perimeter: {p}")


# ============================================================
#                     RECURSION
# ============================================================
# A function that calls ITSELF until a base condition is met
# Every recursion needs:
#   1. Base case  — stops the recursion
#   2. Recursive case — function calls itself


# ── 7. FACTORIAL ─────────────────────────────────────────────
# 5! = 5 x 4 x 3 x 2 x 1 = 120

def factorial(n):
    if n == 0 or n == 1:       # base case
        return 1
    return n * factorial(n-1)  # recursive case

print("\n--- Factorial ---")
for x in [0, 1, 5, 6, 10]:
    print(f"  {x}! = {factorial(x)}")


# ── 8. FIBONACCI ─────────────────────────────────────────────
# 0 1 1 2 3 5 8 13 ...
# fib(n) = fib(n-1) + fib(n-2)

def fibonacci(n):
    if n == 0:                          # base case 1
        return 0
    if n == 1:                          # base case 2
        return 1
    return fibonacci(n-1) + fibonacci(n-2)   # recursive case

print("\n--- Fibonacci Sequence ---")
print("  First 10 terms:", [fibonacci(i) for i in range(10)])


# ── 9. SUM OF DIGITS ─────────────────────────────────────────
# sum_digits(1234) = 1+2+3+4 = 10

def sum_digits(n):
    if n == 0:                     # base case
        return 0
    return (n % 10) + sum_digits(n // 10)   # last digit + rest

print("\n--- Sum of Digits ---")
print("  sum_digits(1234) =", sum_digits(1234))
print("  sum_digits(9876) =", sum_digits(9876))


# ── 10. POWER ────────────────────────────────────────────────
# power(2, 5) = 2^5 = 32

def power(base, exp):
    if exp == 0:                        # base case — anything^0 = 1
        return 1
    return base * power(base, exp - 1) # recursive case

print("\n--- Power ---")
print("  2^5 =", power(2, 5))
print("  3^4 =", power(3, 4))


# ── 11. COUNT DOWN using RECURSION ───────────────────────────

def countdown(n):
    if n < 0:                      # base case
        print("  Blast off!")
        return
    print(f"  {n}...")
    countdown(n - 1)               # calls itself with smaller value

print("\n--- Countdown ---")
countdown(5)


# ── 12. USER INPUT + RECURSION ───────────────────────────────

print("\n--- Your Factorial ---")
num = int(input("Enter a number to find factorial: "))

if num < 0:
    print("Factorial not defined for negative numbers.")
else:
    print(f"  {num}! = {factorial(num)}")