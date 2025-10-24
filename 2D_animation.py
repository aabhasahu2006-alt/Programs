#Implement a simple 2D animation for a moving car using transformation techniques.


import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.animation as animation

# Create the figure and axis
fig, ax = plt.subplots()
ax.set_xlim(0, 120)
ax.set_ylim(0, 60)
ax.set_aspect('equal')
ax.set_title("2D Car Animation with Translation")

# Car parts
car_body = patches.Rectangle((0, 10), 40, 10, color='teal')  # Main body
car_roof = patches.Polygon([[10, 20], [15, 30], [25, 30], [30, 20]], color='crimson')  # Roof
window1 = patches.Polygon([[16, 21], [17, 28], [23, 28], [24, 21]], color='pink')  # Window
wheel1 = patches.Circle((10, 10), 3, color='maroon')  # Front wheel
wheel2 = patches.Circle((30, 10), 3, color='maroon')  # Rear wheel

# Add patches to the axis
for part in [car_body, car_roof, window1, wheel1, wheel2]:
    ax.add_patch(part)

# Animation function
def animate(frame):
    dx = frame * 0.5  # Move right by 0.5 units per frame

    # Move body
    car_body.set_xy((dx, 10))

    # Move roof
    roof_coords = [[10 + dx, 20], [15 + dx, 30], [25 + dx, 30], [30 + dx, 20]]
    car_roof.set_xy(roof_coords)

    # Move window
    window_coords = [[16 + dx, 21], [17 + dx, 28], [23 + dx, 28], [24 + dx, 21]]
    window1.set_xy(window_coords)

    # Move wheels
    wheel1.center = (10 + dx, 10)
    wheel2.center = (30 + dx, 10)

    return car_body, car_roof, window1, wheel1, wheel2

# Create animation
ani = animation.FuncAnimation(fig, animate, frames=160, interval=50, blit=True)

plt.show()