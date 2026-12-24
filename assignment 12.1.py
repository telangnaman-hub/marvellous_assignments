def check_vowel(ch):
    ch = ch.lower()
    if len(ch) == 1 and ch.isalpha():
        if ch in ('a', 'e', 'i', 'o', 'u'):
            return "Vowel"
        else:
            return "Consonant"
    return "Invalid Input"

def main():
    char = input("Enter a character: ")
    print(check_vowel(char))

if __name__ == "__main__":
    main()
