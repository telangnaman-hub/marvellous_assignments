def is_palindrome(num):
    if num < 0:
        return False
    original = num
    rev = 0
    while num > 0:
        rev = (rev * 10) + (num % 10)
        num //= 10
    return original == rev

def main():
    no = int(input("Enter a number: "))
    if is_palindrome(no):
        print("Palindrome")
    else:
        print("Not a Palindrome")

if __name__ == "__main__":
    main()
