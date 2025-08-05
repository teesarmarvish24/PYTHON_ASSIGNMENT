# This program acts as a simple calculator, performing basic arithmetic operations.
#If a value is entered. It will simply proceed with the given input or exit if an error occurs.

print("Welcome to the Basic Calculator!")

# Get the first number from the user
# If a non-numeric value is entered, a ValueError will occur.
num1 = float(input("Enter the first number: "))

# Get the second number from the user
# If a non-numeric value is entered, a ValueError will occur.
num2 = float(input("Enter the second number: "))

# Get the desired operation from the user
operation = input("Enter the operation (+, -, *, /): ").strip()

result = None # Initialize result variable

# Perform the chosen operation
if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        # Handle division by zero without a loop to re-prompt
        print("Error: Division by zero is not allowed.")
        # The program will exit after this message as there's no loop to continue
else:
    # Handle invalid operation without a loop to re-prompt
    print("Error: Invalid operation entered. Please choose from +, -, *, /.")

# Print the result in the specified format, if a valid operation was performed
if result is not None:
    print(f"{num1} {operation} {num2} = {result}")
