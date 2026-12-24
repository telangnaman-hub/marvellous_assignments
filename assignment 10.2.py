def sum_natural(num):
    total = 0
    for i in range(1, num + 1):
        total += i
    return total

def main():
    no = int(input("Enter a number: "))
    result = sum_natural(no)
    print(result)

if __name__ == "__main__":
    main()
