# Simple Calculator in Python
# This program performs basic arithmetic operations with comments for clarity.

# Function to add two numbers

def add(a, b):
    return a + b

# Function to subtract two numbers

def subtract(a, b):
    return a - b

# Function to multiply two numbers

def multiply(a, b):
    return a * b

# Function to divide two numbers

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

# Function to find the remainder of division

def modulus(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a % b

# Main calculator function

def calculator():
    print("Welcome to the Calculator")
    print("Choose an operation: +, -, *, /, %")

    while True:
        try:
            # Take input from the user
            num1 = float(input("Enter first number: "))
            operator = input("Enter operator: ")
            num2 = float(input("Enter second number: "))

            # Perform the chosen operation
            if operator == '+':
                result = add(num1, num2)
            elif operator == '-':
                result = subtract(num1, num2)
            elif operator == '*':
                result = multiply(num1, num2)
            elif operator == '/':
                result = divide(num1, num2)
            elif operator == '%':
                result = modulus(num1, num2)
            else:
                print("Invalid operator")
                continue

            # Display the result
            print(f"Result: {result}")

        except ValueError:
            print("Please enter valid numbers.")

        # Ask whether the user wants to continue
        again = input("Do you want to calculate again? (y/n): ").lower()
        if again != 'y':
            print("Goodbye!")
            break


# Run the calculator when the script is executed
if __name__ == "__main__":
    calculator()