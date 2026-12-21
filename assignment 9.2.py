def checkgreater(a,b):
    if a>b:
        print("the greater number is",a)
    elif b>a:
        print("the greater number is",b)
    else:
        print("both the numbers are equal")

def main():
    num1 = int(input("enter first number:"))
    num2 = int(input("enter second number:"))

    checkgreater(num1,num2)

if __name__ == "__main__":
    main()