def count_digits(num):
    num = abs(num)
    if num == 0:
        return 1
    count = 0
    while num > 0:
        num //= 10
        count += 1
    return count

def main():
    no = int(input("Enter a number: "))
    print(count_digits(no))

if __name__ == "__main__":
    main()
