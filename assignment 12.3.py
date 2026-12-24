def arithmetic_operations(a, b):
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    if b != 0:
        print("Division:", a / b)
    else:
        print("Division: Cannot divide by zero")

def main():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    arithmetic_operations(num1, num2)

if __name__ == "__main__":
    main()
