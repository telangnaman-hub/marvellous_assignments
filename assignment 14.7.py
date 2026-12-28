div_by_5 = lambda x: x % 5 == 0

def main():

    num = int(input("enter a no.: "))
    print(div_by_5(num))

if __name__ == "__main__":
    main()