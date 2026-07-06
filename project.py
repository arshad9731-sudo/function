import math

def calculate_circumference(radius):
    """
    Calculates the circumference of a circle given its radius.
    """
    return 2 * math.pi * radius

# Example usage:
circle_radius = 5
result = calculate_circumference(circle_radius)

print(f"The circumference of a circle with radius {circle_radius} is: {result:.2f}")
