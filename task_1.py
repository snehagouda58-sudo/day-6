# Function to calculate area and perimeter of rectangle
def calc_rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter   # returning both values as tuple


# Taking user input
length = float(input("Enter length: "))
width = float(input("Enter width: "))

# Calling the function
area, perimeter = calc_rectangle(length, width)

# Printing the result
print("Area:", area, ", Perimeter:", perimeter)