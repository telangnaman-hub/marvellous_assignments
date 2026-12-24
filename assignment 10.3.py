def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact *= i
    return fact

def main():
    no = int(input("Enter a number: "))
    result = factorial(no)
    print(result)

if __name__ == "__main__":
    main()
