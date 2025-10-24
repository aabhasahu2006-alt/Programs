#Write a program to implement the DDA line drawing algorithm.

import matplotlib.pyplot as plt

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

# Example: draw a line from (2, 3) to (10, 8)
x_start, y_start = 2, 3
x_end, y_end = 10, 8

line_points = dda_line(x_start, y_start, x_end, y_end)

# Plotting the line
x_coords, y_coords = zip(*line_points)
plt.figure(figsize=(6, 6))
plt.plot(x_coords, y_coords, marker='o', color='blue')
plt.title("DDA Line Drawing Algorithm")
plt.grid(True)
plt.gca().set_aspect('equal', adjustable='box')
plt.show()

