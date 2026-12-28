from functools import reduce

def sum(nums):
    return reduce(lambda a,b: a + b,nums)

def main():
    nums = [10,20,30,40]
    print("Addition:",sum(nums))

if __name__ == "__main__":
    main()