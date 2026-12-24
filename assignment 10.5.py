def print_odd(num):
    for i in range(1, num + 1, 2):
        print(i, end=" ")
    print()

def main():
    no = int(input("Enter a number: "))
    print_odd(no)

if __name__ == "__main__":
    main()
