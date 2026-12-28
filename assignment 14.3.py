max = lambda a,b: a if a > b else b

def main():

    num1 = float(input("enter first no.: "))
    num2 = float(input("enter second no.: "))
    print("Maximum:", max(num1, num2))

if __name__ == "__main__":
    main()