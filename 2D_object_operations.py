import math
import matplotlib.pyplot as plt

# Define a triangle
points = [
    [0, 0],
    [1, 0],
    [0.5, 1],
    [0, 0]  # Close the triangle
]

# Functions for transformations
def translate(points, tx, ty):
    return [[x + tx, y + ty] for x, y in points]

def rotate(points, angle_degrees):
    angle = math.radians(angle_degrees)
    return [[x * math.cos(angle) - y * math.sin(angle),
             x * math.sin(angle) + y * math.cos(angle)] for x, y in points]

def scale(points, sx, sy):
    return [[x * sx, y * sy] for x, y in points]

# Apply transformations
translated = translate(points, 2, 1)
rotated = rotate(points, 45)
scaled = scale(points, 2, 0.5)

# Plotting
def plot_shape(shape, label):
    x_vals = [p[0] for p in shape]
    y_vals = [p[1] for p in shape]
    plt.plot(x_vals, y_vals, label=label, marker='o')

plt.figure(figsize=(8, 6))
plot_shape(points, "Original")
plot_shape(translated, "Translated")
plot_shape(rotated, "Rotated 45°")
plot_shape(scaled, "Scaled 2x, 0.5y")

plt.legend()
plt.grid(True)
plt.axis('equal')
plt.title("2D Transformations")
plt.show()