from functools import reduce

def max(nums):
    return reduce(lambda a,b: a if a > b else b,nums)

def main():
    nums = [12,45,7,89,23]
    print("Maximum:", max(nums))

if __name__ == "__main__":
    main()