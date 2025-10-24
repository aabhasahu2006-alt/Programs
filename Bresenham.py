#Write a program to implement the bressenham line drawing algorithm


import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    points = []

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1
    decision = dx - dy

    x, y = x1, y1

    while True:
        points.append((x, y))
        if x == x2 and y == y2:
            break
        e2 = 2 * decision
        if e2 > -dy:
            decision -= dy
            x += sx
        if e2 < dx:
            decision += dx
            y += sy

    return points

# Example: draw a line from (6, 9) to (10, 5)
x_start, y_start = 2, 3
x_end, y_end = 10, 8

line_points = bresenham_line(x_start, y_start, x_end, y_end)

# Plotting the line

x_coords, y_coords = zip(*line_points)
plt.figure(figsize=(6, 6))
plt.plot(x_coords, y_coords, marker='o', color='green')
plt.title("Bresenham Line Drawing Algorithm")
plt.grid(True)
plt.gca().set_aspect('equal', adjustable='box')
plt.show()