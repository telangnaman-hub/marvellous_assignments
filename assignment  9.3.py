def square(num):
    return num ** 2

def main():
    num=int(input("enter a number: "))
    result = square(num)
    print(result)

if __name__ == "__main__":
    main()