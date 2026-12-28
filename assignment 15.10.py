def even(nums):
    return len(list(filter(lambda no: no % 2 == 0,nums)))

def main():
    nums = [1,2,3,4,5,6,7,8,9,10,11]
    print("count of even numbers is:",even(nums))

if __name__ == "__main__":
    main()