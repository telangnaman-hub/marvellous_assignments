def print_reverse(num):
    for i in range(num, 0, -1):
        print(i, end=" ")
    print()

def main():
    no = int(input("Enter a number: "))
    print_reverse(no)

if __name__ == "__main__":
    main()
