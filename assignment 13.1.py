def area_rectangle(length, width):
    return length * width

def main():
    length = float(input("Enter length of rectangle: "))
    width = float(input("Enter width of rectangle: "))
    print("Area of Rectangle:", area_rectangle(length, width))

if __name__ == "__main__":
    main()
