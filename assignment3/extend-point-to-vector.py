import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def distance(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)


class Vector(Point):
    def __str__(self):
        return f"Vector(x: {self.x}, y: {self.y})"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)


# Point functionality
p1 = Point(0, 0)
p2 = Point(3, 4)
p3 = Point(0, 0)

print(f"Point 1: {p1}")
print(f"Point 2: {p2}")
print(f"Are p1 and p3 equal? {p1 == p3}")
print(f"Are p1 and p2 equal? {p1 == p2}")
print(f"Distance between p1 and p2: {p1.distance(p2)}")
print("\n")

# Vector functionality
v1 = Vector(1, 2)
v2 = Vector(3, 4)
v3 = v1 + v2
print(f"Vector 1: {v1}")
print(f"Vector 2: {v2}")
print(f"Vector 3 (v1 + v2): {v3}")
