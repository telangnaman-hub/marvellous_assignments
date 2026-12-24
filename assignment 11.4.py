def reverse_number(num):
    sign = -1 if num < 0 else 1
    num = abs(num)
    rev = 0
    while num > 0:
        rev = (rev * 10) + (num % 10)
        num //= 10
    return sign * rev

def main():
    no = int(input("Enter a number: "))
    print(reverse_number(no))

if __name__ == "__main__":
    main()
