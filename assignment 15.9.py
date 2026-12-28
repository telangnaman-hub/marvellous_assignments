from functools import reduce

def product(nums):
    return reduce(lambda a,b: a * b,nums)

def main():
    
    nums = [1,2,3,4,5]
    print("product:",product(nums))

if __name__ == "__main__":
    main()