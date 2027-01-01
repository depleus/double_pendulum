import matplotlib.patches as patches
import matplotlib.pyplot as plt
# Add a circle
def add_circle(x_data, y_data, radius):
    circle = patches.Circle((x_data, y_data), radius=0.1)
    ax.add_patch(circle)