#Project 1 - Shape Calculator - Fall 2024  Author: Tihnan Azfar Ahmed and VT pid: 9067-26754
#Describe the program here: the program uses various defined functions and incorporates it into the main function that runs a nested conditonal loop to facilitate user inpurt for calculating dimensions of inputted shape

#I have neither given or received unauthorized assistance on this assignment.
#Signed:Tihnan Azfar Ahmed
import math

def process_circle(radius): # Determines and calls the appropriate circle processing shape function based on user input, parameters: radius, returns area and circumfurance
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    return area, circumference

def process_square(side): #Determines and calls the appropriate square processing shape function based on user input, parameters: side, returns area and perimeter
    area = side ** 2
    perimeter = 4 * side
    return area, perimeter

def process_rectangle(length, width): #Determines and calls the appropriate rectangle processing shape function based on user input, parameters: length, width, returns area and perimeter
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

def process_triangle(base, height): #Determines and calls the appropriate triangle processing shape function based on user input, parameters: base, height, returns surface area and perimeter
    area = 0.5 * base * height
    perimeter = base * 3  
    return area, perimeter # avoiding a conditional boolean statement for my own convenience 

def process_sphere(radius): #Determines and calls the appropriate sphere processing shape function based on user input, parameters: radius, returns surface area and circumfurance
    volume = (4/3) * math.pi * radius ** 3
    surface_area = 4 * math.pi * radius ** 2
    return volume, area

def process_cube(side): #Determines and calls the appropriate cube processing shape function based on user input, parameters: side returns surface area and volume
    volume = side ** 3
    surface_area = 6 * (side ** 2)
    return volume, surface_area

def process_cylinder(radius, height): #Determines and calls the appropriate cylinder processing shape function based on user input, parameters: radius, height, returns surface area and volume
    volume = math.pi * radius ** 2 * height
    surface_area = 2 * math.pi * radius * (radius + height)
    return volume, surface_area
print("Welcome to the Shape Calculator!") 
def main(): #The main function that drives the program and incorporates the loop of processing shapes, taking dimensions, no paramters, no return value
    while True: #While loop that loops the sequence while it remains True
        print("\nChoose a shape from the following:")
        print("1. Circle")
        print("2. Square")
        print("3. Rectangle")
        print("4. Triangle")
        print("5. Sphere")
        print("6. Cube")
        print("7. Cylinder")
        choice = input("\nEnter the number corresponding to your choice (or Q to quit): ")

        if choice.upper() == 'Q': #upper case if user inputs small letter q 
            print("\nThanks for using the Shape Calculator!")
            break #distinguishing this conditional sequence from the next one


        if choice == '1': #Nested elseifloop for taking values for the shapes  
            radius = float(input("Enter the radius of the circle: "))
            area, circumference = process_circle(radius)
            print(f"\nShape: Circle\nRadius: {radius}\nArea: {area:.2f}\nCircumference: {circumference:.2f}")

        elif choice == '2':
            side = float(input("Enter the side length of the square: "))
            area, perimeter = process_square(side)
            print(f"\nShape: Square\nSide Length: {side}\nArea: {area:.2f}\nPerimeter: {perimeter:.2f}") #Escape sequence for strings since we want to display the text in seperated lines

        elif choice == '3':
            length = float(input("Enter the length of the rectangle: "))
            width = float(input("Enter the width of the rectangle: "))
            area, perimeter = process_rectangle(length, width)
            print(f"\nShape: Rectangle\nLength: {length}\nWidth: {width}\nArea: {area:.2f}\nPerimeter: {perimeter:.2f}")

        elif choice == '4':
            base = float(input("Enter the base length of the triangle: "))
            height = float(input("Enter the height of the triangle: "))
            area, perimeter = process_triangle(base, height)
            print(f"\nShape: Triangle\nBase Length: {base}\nHeight: {height}\nArea: {area:.2f}\nPerimeter (Equilateral): {perimeter:.2f}")

        elif choice == '5':
            radius = float(input("Enter the radius of the sphere: "))
            volume, surface_area = process_sphere(radius)
            print(f"\nShape: Sphere\nRadius: {radius:.2f}\nVolume: {volume:.2f}\nSurface Area: {surface_area:.2f}")

        elif choice == '6':
            side = float(input("Enter the side length of the cube: "))
            volume, surface_area = process_cube(side)
            print(f"\nShape: Cube\nSide Length: {side:.2f}\nVolume: {volume:.2f}\nSurface Area: {surface_area:.2f}")

        elif choice == '7':
            radius = float(input("Enter the radius of the cylinder: "))
            height = float(input("Enter the height of the cylinder: "))
            volume, surface_area = process_cylinder(radius, height)
            print(f"\nShape: Cylinder\nRadius: {radius:.2f}\nHeight: {height:.2f}\nVolume: {volume:.2f}\nSurface Area: {surface_area:.2f}")

        else:
            print("Invalid choice. Please choose a valid option.")
        
if __name__ == "__main__":
   main()

