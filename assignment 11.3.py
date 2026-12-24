def sum_of_digits(num):
    num = abs(num)
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    return total

def main():
    no = int(input("Enter a number: "))
    print(sum_of_digits(no))

if __name__ == "__main__":
    main()
