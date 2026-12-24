def print_even(num):
    for i in range(2, num + 1, 2):
        print(i, end=" ")
    print()

def main():
    no = int(input("Enter a number: "))
    print_even(no)

if __name__ == "__main__":
    main()
