largest = lambda a,b,c: max(a,b,c)

def main():

    num1 = float(input("enter first no.: "))
    num2 = float(input("enter second no.: "))
    num3 = float(input("enter third no.: "))
    print("Largest:", largest(num1, num2, num3))

if __name__ == "__main__":
    main()