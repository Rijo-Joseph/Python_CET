from graphics import circle, rectangle
from graphics.graphics_3D import cuboid,sphere


l = int(input("Enter the length of rectangle:"))
b = int(input("Enter the breadth of rectangle:"))
r = int(input("Enter the radius of circle:"))
print()
print("Rectangle Area:", rectangle.area(l, b))
print("Rectangle Perimeter:", rectangle.perimeter(l, b))
print()
print("Circle Area:", circle.area(r))
print("Circle Perimeter:", circle.perimeter(r))
print()

cl = int(input("Enter the length of cuboid:"))
cb = int(input("Enter the breadth of cuboid:"))
ch = int(input("Enter the height of cuboid:"))
sr = int(input("Enter the radius of sphere:"))
print()
print("Cuboid Surface Area:", cuboid.area(cl, cb, ch))
print("Cuboid Perimeter:", cuboid.perimeter(cl, cb, ch))
print()
print("Sphere Surface Area:", sphere.area(sr))
print("Sphere Perimeter:", sphere.perimeter(sr))