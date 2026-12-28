def strings(words):
    return list(filter(lambda s: len(s) > 5, words))

def main():
    words = ["jyotiraditya","avani","naman", "", "python"]
    print("Strings with length > 5:",strings(words))

if __name__ == "__main__":
    main()