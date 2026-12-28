def squares(nums):
    return list(map(lambda no: no * no,nums))

def main():

    nums = [1,2,3,4,5]
    print("Squares:", squares(nums))

if __name__ == "__main__":
    main()