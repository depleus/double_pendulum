import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
import matplotlib.animation as animation
import matplotlib.patches as patches

# L1, L1, m1, m2, g
z = [1, 1, 1, 1, 9.81]

def double_pendulum(t, y):
    th1, w1, th2, w2 = y
    L1, L2, m1, m2, g = z
    delta = th1 - th2
    M = np.array([[(m1 + m2) * L1, m2 * L2 * np.cos(delta)],
                [L1 * np.cos(delta) , L2]])
    b = np.array([(-m2 * L2 * (w2**2) * np.sin(delta)) - ((m1 + m2) * g * np.sin(th1)),
                (L1 * (w1**2) * np.sin(delta)) - g * np.sin(th2)])

    dw1, dw2 = np.linalg.solve(M,b)
    return np.array([w1, dw1, w2, dw2])

t_step = np.linspace(0, 100, 1000)
doub_pend_sol = solve_ivp(double_pendulum, [0, 100], [np.pi/2, 0, 0, 0], method="RK45", t_eval = t_step)

t = doub_pend_sol.t
y1 = doub_pend_sol.y

fig, ax = plt.subplots()

x_data_1 = np.sin(y1[0])
y_data_1 = - np.cos(y1[0])
circle_1 = patches.Circle((x_data_1[0],y_data_1[0]), radius=0.1)
ax.add_patch(circle_1)

x_data_2 = np.sin(y1[0]) + np.sin(y1[2])
y_data_2 = -(np.cos(y1[0]) + np.cos(y1[2]))
circle_2 = patches.Circle((x_data_2[0],y_data_2[0]), radius=0.1)
ax.add_patch(circle_2)

ax.set(xlim=(-3,3), ylim=(-3,3))


def update(frame):
    x_1 = x_data_1[frame]
    y_1 = y_data_1[frame]
    circle_1.set_center((x_1,y_1))

    x_2 = x_data_2[frame]
    y_2 = y_data_2[frame]
    circle_2.set_center((x_2,y_2))

    return (circle_1,circle_2)
    

ani = animation.FuncAnimation(fig=fig, func=update, frames=30, interval=50)
ani.save("animation.mp4", writer="ffmpeg", fps=30, dpi=150)

plt.show()