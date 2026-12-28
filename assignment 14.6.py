is_odd = lambda no: no % 2 != 0

def main():
    num = int(input("Enter a number: "))
    print(is_odd(num))

if __name__ == "__main__":
    main()