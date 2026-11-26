
import random


def get_random_color():
    # generate a random color
    red = random.randint(30, 120)
    green = random.randint(100, 210)
    blue = random.randint(180, 255)

    return f"{red}, {green}, {blue}"


def get_random_circle():
    # generate a random circle
    radius = random.randint(10, 50)

    x = random.randint(radius, 500 - radius)
    y = random.randint(radius, 500 - radius)

    color = get_random_color()

    return f"Circle; {x}, {y}; {radius}; {color}"


def get_random_rectangle():
    # generate a random rectangle
    x1 = random.randint(0, 450)
    y1 = random.randint(0, 450)

    x2 = random.randint(x1 + 20, 500)
    y2 = random.randint(y1 + 20, 500)

    color = get_random_color()

    return f"Rectangle; {x1}, {y1}; {x2}, {y2}; {color}"


def generate_shapes(number_of_shapes, drawing_file):
    # generate the requested number of shapes
    for count in range(number_of_shapes):

        shape_type = random.choice(["Circle", "Rectangle"])

        if shape_type == "Circle":
            shape_line = get_random_circle()
        else:
            shape_line = get_random_rectangle()

        # write the shape to the drawing file
        drawing_file.write(shape_line + "\n")


def main():
    # get the drawing file name
    file_name = input("Enter the drawing file name to create: ")

    # get the number of shapes
    number_of_shapes = int(input("Enter the number of shapes to make: "))

    # create the drawing file
    with open(file_name, "w") as drawing_file:
        generate_shapes(number_of_shapes, drawing_file)


if __name__ == "__main__":
    main()