def calculator():
    """
    A simple Python program that acts as a basic calculator.
    """
    try:
        # Get the first number from the user
        num1 = float(input("Enter the first number: "))
        
        # Get the second number from the user
        num2 = float(input("Enter the second number: "))
        
        # Get the desired operation from the user
        operation = input("Enter the operation (+, -, *, /): ")
        
        # Perform the calculation based on the operation
        if operation == '+':
            result = num1 + num2
            print(f"{num1} + {num2} = {result}")
        elif operation == '-':
            result = num1 - num2
            print(f"{num1} - {num2} = {result}")
        elif operation == '*':
            result = num1 * num2
            print(f"{num1} * {num2} = {result}")
        elif operation == '/':
            # Handle division by zero
            if num2 == 0:
                print("Error: Cannot divide by zero.")
            else:
                result = num1 / num2
                print(f"{num1} / {num2} = {result}")
        else:
            print("Error: Invalid operation. Please use +, -, *, or /.")
            
    except ValueError:
        print("Error: Invalid input. Please enter valid numbers.")

# Run the calculator program
calculator()