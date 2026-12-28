def odd(nums):
    return list(filter(lambda no: no % 2 != 0,nums))

def main():
    nums = [1,2,3,4,5,6,7,8]
    print("odd numbers:", odd(nums))

if __name__ == "__main__":
    main()