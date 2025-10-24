#Write a program to draw a polygon using any line drawing algorithm.

import matplotlib.pyplot as plt

# DDA Line Drawing Algorithm
def dda_line(x1, y1, x2, y2):
    points = []
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    for _ in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_inc
        y += y_inc

    return points

# Function to draw polygon by connecting vertices
def draw_polygon(vertices):
    polygon_points = []
    n = len(vertices)
    for i in range(n):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % n]  # Connect last to first
        line = dda_line(x1, y1, x2, y2)
        polygon_points.extend(line)
    return polygon_points

# Define polygon corners (square)
polygon_vertices = [(2, 2), (6, 2), (6, 6), (2, 6)]

# Get all edge points
polygon_points = draw_polygon(polygon_vertices)

# Plot the polygon
x_vals, y_vals = zip(*polygon_points)
plt.plot(x_vals, y_vals, marker='o', color='green')
plt.title("Polygon Drawing with DDA Algorithm")
plt.grid(True)
plt.gca().set_aspect('equal', adjustable='box')
plt.show()