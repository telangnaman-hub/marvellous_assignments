def to_binary(num):
    if num == 0:
        return "0"
    is_negative = num < 0
    num = abs(num)
    binary = ""
    while num > 0:
        binary = str(num % 2) + binary
        num //= 2
    return "-" + binary if is_negative else binary

def main():
    no = int(input("Enter a number: "))
    print(to_binary(no))

if __name__ == "__main__":
    main()
