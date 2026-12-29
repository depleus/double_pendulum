import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
import matplotlib.animation as animation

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

t_step = np.linspace(0, 20, 100)
doub_pend_sol = solve_ivp(double_pendulum, [0, 20], [np.pi, 0, np.pi/2, 0], method="RK45", t_eval = t_step)

t = doub_pend_sol.t
y1 = doub_pend_sol.y

fig, ax = plt.subplots()

x_data = np.sin(y1[0])
y_data = np.cos(y1[0])
scat = ax.scatter(y_data, x_data)
ax.set(xlim=(-2,2), ylim=(-2,2))


def update(frame):
    x = x_data[:frame]
    y = y_data[:frame]
    data = np.stack([x,y]).T
    scat.set_offsets(data)

    return scat

ani = animation.FuncAnimation(fig=fig, func=update, frames=40, interval=300)
plt.show()