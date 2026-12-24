def is_perfect(num):
    if num <= 1:
        return False
    divisor_sum = 0
    for i in range(1, num):
        if num % i == 0:
            divisor_sum += i
    return divisor_sum == num

def main():
    no = int(input("Enter a number: "))
    if is_perfect(no):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()
