def cube(num):
    return num ** 3

def main():
    num = int(input("Enter a number: "))
    result = cube(num)
    print(result)

if __name__ == "__main__":
    main()