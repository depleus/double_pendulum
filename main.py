import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
import matplotlib.animation as animation
from helpers import plotting

# Defining Constants
L1 = 1
L2 = 1
m1 = 1
m2 = 1
g = 9.81
duration = 20
fps = 30

# RK45 for Double Pendulum
def double_pendulum(t, y):
    th1, w1, th2, w2 = y
    delta = th1 - th2
    M = np.array([[(m1 + m2) * L1, m2 * L2 * np.cos(delta)],
                [L1 * np.cos(delta) , L2]])
    b = np.array([(-m2 * L2 * (w2**2) * np.sin(delta)) - ((m1 + m2) * g * np.sin(th1)),
                (L1 * (w1**2) * np.sin(delta)) - g * np.sin(th2)])

    dw1, dw2 = np.linalg.solve(M,b)
    return np.array([w1, dw1, w2, dw2])

t_step = np.linspace(0, duration, duration*fps)
doub_pend_sol = solve_ivp(double_pendulum, [0, duration], [np.pi/2, 0, np.pi/2, 0], method="RK45", t_eval = t_step, r_tol=1e-9, a_tol=1e-9)

t = doub_pend_sol.t
y1 = doub_pend_sol.y


# Plot Data
fig, ax = plt.subplots()

x_data_1 = L1 * np.sin(y1[0])
y_data_1 = - L1 * np.cos(y1[0])
circle_1 = plotting.add_circle(x_data_1[0], y_data_1[0], 0.1)

x_data_2 = L1 * np.sin(y1[0]) + L2 * np.sin(y1[2])
y_data_2 = -(L1 * np.cos(y1[0]) + L2 * np.cos(y1[2]))
circle_2 = patches.Circle((x_data_2[0],y_data_2[0]), radius=0.1)
ax.add_patch(circle_2)

ax.set(xlim=(-4,4), ylim=(-4,4))

def update(frame):
    x_1 = x_data_1[frame]
    y_1 = y_data_1[frame]
    circle_1.set_center((x_1,y_1))

    x_2 = x_data_2[frame]
    y_2 = y_data_2[frame]
    circle_2.set_center((x_2,y_2))

    return (circle_1,circle_2)
    

ani = animation.FuncAnimation(fig=fig, func=update, frames=len(t_step), interval=len(t_step)/duration)
#ani.save("animation.mp4", writer="ffmpeg", fps=30, dpi=150)

plt.show()