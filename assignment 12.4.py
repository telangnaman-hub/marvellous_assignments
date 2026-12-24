def print_numbers(num):
    for i in range(1, num + 1):
        print(i, end=" ")
    print()

def main():
    no = int(input("Enter a number: "))
    print_numbers(no)

if __name__ == "__main__":
    main()
