# ============================================================
#              LOOPS DEMO — Python
# ============================================================


# ── 1. FOR LOOP — print multiplication table ────────────────

num = int(input("Enter a number for multiplication table: "))

print(f"\n--- Multiplication Table of {num} ---")

for i in range(1, 11):
    print(f"  {num} x {i} = {num * i}")

# ── 2. FOR LOOP with BREAK — find first even number ─────────

numbers = [7, 13, 5, 22, 9, 4, 18]

print("\n--- Find First Even Number ---")
print("List:", numbers)

for n in numbers:
    if n % 2 == 0:
        print(f"  First even number found: {n}")
        break                          # stop as soon as first even is found
else:
    print("  No even number found in the list.")


# ── 3. FOR LOOP with CONTINUE — skip vowels ─────────────────

word = input("\nEnter a word to remove vowels: ")
vowels = "aeiou"
result = ""

print(f"--- Removing Vowels from '{word}' ---")

for ch in word.lower():
    if ch in vowels:
        continue                       # skip vowels, process rest
    result += ch

print(f"  After removing vowels: {result}")


# ── 4. FOR-ELSE — search for a name ─────────────────────────

students = ["Aman", "Priya", "Rohan", "Sneha", "Karan"]
search   = input("\nEnter a student name to search: ")

print(f"--- Searching for '{search}' ---")

for s in students:
    if s.lower() == search.lower():
        print(f"  '{s}' FOUND in the list!")
        break                          # found — skip the else block
else:
    # runs ONLY if loop completed without hitting break
    print(f"  '{search}' NOT found in the list.")


# ── 5. WHILE LOOP — simple countdown ────────────────────────

print("\n--- Countdown Timer ---")
count = 5

while count > 0:
    print(f"  {count}...")
    count -= 1

print("  Blast off!")


# ── 6. WHILE LOOP with BREAK — guess the number ─────────────

import random

secret = random.randint(1, 10)
print("\n--- Guess the Number (1 to 10) ---")

while True:                            # infinite loop — exits via break
    guess = int(input("  Your guess: "))

    if guess < secret:
        print("  Too low! Try again.")
    elif guess > secret:
        print("  Too high! Try again.")
    else:
        print(f"  Correct! The number was {secret}.")
        break                          # exit loop on correct guess


# ── 7. WHILE LOOP with CONTINUE — skip negative numbers ─────

print("\n--- Sum of Positive Numbers (enter 0 to stop) ---")
total = 0

while True:
    val = int(input("  Enter a number: "))

    if val == 0:
        break                          # stop input

    if val < 0:
        print("  Negative number skipped.")
        continue                       # skip negatives, don't add to total

    total += val
    print(f"  Running total: {total}")

print(f"  Final Sum: {total}")


# ── 8. NESTED FOR LOOP — pattern ────────────────────────────

rows = int(input("\nEnter rows for star pattern: "))

print("--- Star Pattern ---")

for i in range(1, rows + 1):
    for j in range(i):                 # inner loop builds each row
        print("*", end=" ")
    print()                            # newline after each row