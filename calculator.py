# Simple Calculator

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def calculator():
    print("===========================")
    print("   Simple Calculator 🧮   ")
    print("===========================")
    print("Operations: +  -  *  /")
    print("Type 'quit' to exit")
    print("===========================")

    while True:
        num1 = input("\nEnter first number: ")
        if num1 == 'quit':
            break

        operation = input("Enter operation (+, -, *, /): ")

        num2 = input("Enter second number: ")
        if num2 == 'quit':
            break

        num1 = float(num1)
        num2 = float(num2)

        if operation == '+':
            print(f"Result: {add(num1, num2)}")
        elif operation == '-':
            print(f"Result: {subtract(num1, num2)}")
        elif operation == '*':
            print(f"Result: {multiply(num1, num2)}")
        elif operation == '/':
            print(f"Result: {divide(num1, num2)}")
        else:
            print("Invalid operation!")

if __name__ == "__main__":
    calculator()
