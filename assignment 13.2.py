import math

def area_circle(radius):
    return math.pi * (radius ** 2)

def main():
    radius = float(input("Enter radius of circle: "))
    print("Area of Circle:", round(area_circle(radius), 2))

if __name__ == "__main__":
    main()
