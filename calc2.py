def add(x, y):
    try:
         x + y
    except TypeError:
        fail = 1
    if fail == 1:
        return "Error: Invalid input. Please enter numeric values."
    else:
        return (x + y)
def subtract(x, y):
    try:
        x - y
    except TypeError:
        fail = 1
    if fail == 1:
        return "Error: Invalid input. Please enter numeric values."
    else:
        return (x - y)
def multiply(x, y):
    try:
        x * y
    except TypeError:
        fail = 1
    if fail == 1:
        return "Error: Invalid input. Please enter numeric values."
    else:
        return (x * y)
def divide(x, y):
    try:
        x / y
    except ZeroDivisionError:
        fail = 2
    except TypeError:
        fail = 1
    if fail == 2:
        return "Error: Division by zero is not allowed."
    elif fail == 1:
        return "Error: Invalid input. Please enter numeric values."
    else:
        return (x / y)
print("Use, add, subtract, multiply or divide to perform calculations.")
calculation = input("Enter the calculation you want to perform: ")
if calculation == "add":
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    result = add(num1, num2)
    if isinstance(result, str):
        print(result)
    else:
        print("Result:", result)
elif calculation == "subtract":
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    result = subtract(num1, num2)
    if isinstance(result, str):
        print(result)
    else:
        print("Result:", result)
elif calculation == "multiply":
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    result = multiply(num1, num2)
    if isinstance(result, str):
        print(result)
    else:
        print("Result:", result)
elif calculation == "divide":
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    result = divide(num1, num2)
    if isinstance(result, str):
        print(result)
    else:
        print("Result:", result)
else:
    print("Error: Invalid calculation type. Please choose from add, subtract, multiply, or divide.")
    exit()
exit()