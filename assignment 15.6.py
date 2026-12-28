from functools import reduce

def min(nums):
    return reduce(lambda a,b: a if a < b else b,nums)

def main():
    nums = [12,45,7,89,23]
    print("Minimum:",min(nums))

if __name__ == "__main__":
    main()