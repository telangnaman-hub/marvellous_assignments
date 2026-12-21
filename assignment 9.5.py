def checkdivisible(num):
    if num % 3 == 0 and num % 5 == 0:
        print("divisible by 3 and 5")
    else:
        print("not divisible by 3 and 5")

def main():
    num = int(input("enter a number: "))
    checkdivisible(num)

if __name__ == "__main__":
    main()