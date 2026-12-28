def div(nums):
    return list(filter(lambda no: no % 3 == 0 and no % 5 == 0,nums))

def main():
    
    nums = [10,15,20,30,45,50]
    print("divisible by 3 and 5:", div(nums))

if __name__ == "__main__":
    main()