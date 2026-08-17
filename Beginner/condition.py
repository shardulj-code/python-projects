# ==================== STUDENT GRADE CHECKER ====================

name = input("Enter your name: ")
grade = input("Enter your grade (A/B/C/D/F): ")
city = input("Enter your city: ")

grade = grade.lower()   # normalize input — works for both 'A' and 'a'
city  = city.lower()

# ── and / or / in ──────────────────────────────────────────────

metro_cities = {"mumbai", "delhi", "bangalore", "pune", "chennai"}

is_metro    = city in metro_cities          # 'in' keyword
is_topper   = grade == "a"
is_pass     = grade in {"a", "b", "c"}     # 'in' with a set

# ── if / elif / else ───────────────────────────────────────────

print(f"\n--- Result for {name.title()} ---")

if grade == "a" and is_metro:
    print("Outstanding! Top scorer from a metro city.")

elif grade == "a" and not is_metro:
    print("Outstanding! Top scorer — even from a smaller city, impressive!")

elif grade == "b" and is_metro:
    print("Good performance. Metro resources should help you reach A next time.")

elif grade == "b" or grade == "c":
    print("Decent result. Keep pushing — you can do better!")

elif grade == "d":
    print("You passed, but just barely. Needs serious improvement.")

elif grade == "f":
    print("Unfortunately you failed. Don't give up — reappear and try again.")

else:
    print(f"'{grade.upper()}' is not a valid grade. Please enter A, B, C, D, or F.")

# ── bonus: scholarship check using and + or ────────────────────

print("\n--- Scholarship Check ---")

if (grade == "a" or grade == "b") and is_metro:
    print("You are eligible for the Metro Merit Scholarship!")

elif grade == "a" and not is_metro:
    print("You qualify for the Rural Topper Scholarship!")

elif not is_pass:
    print("No scholarship — focus on passing first.")

else:
    print("Keep improving your grade to unlock scholarships.")

# ── city recognition using 'in' ────────────────────────────────

print("\n--- City Info ---")

if city in metro_cities:
    print(f"{city.title()} is a recognised metro city.")
else:
    print(f"{city.title()} is not in our metro list.")