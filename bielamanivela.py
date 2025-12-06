import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
import math

# -----------------------
# Datos iniciales
# -----------------------
longitudbarra1 = 5
longitudbarra2 = 8
angulo_inicial = 45  # grados

# Función polar -> cartesianas
def polar2cart(long, ang_rad):
    return long * math.cos(ang_rad), long * math.sin(ang_rad)

# -----------------------
# Configuración de figura
# -----------------------
fig, ax = plt.subplots()
ax.set_xlim(-10, (longitudbarra1 + longitudbarra2) * 1.2)
ax.set_ylim(-10, 10)
ax.set_aspect("equal")
ax.axvline(0, color="k", lw=0.5)
ax.axhline(0, color="k", lw=0.5)

# Barra 1 y 2 como quivers
V1 = ax.quiver(0, 0, 0, 0, angles="xy", scale=1, scale_units="xy", color="blue")
V2 = ax.quiver(0, 0, 0, 0, angles="xy", scale=1, scale_units="xy", color="red")

# Pistón en punta de V2
piston, = ax.plot([], [], 's', color='green', markersize=10)  # cuadrado verde

# Círculo en trayectoria de V1
circle, = ax.plot([], [], 'o', color='orange', markersize=6)

# -----------------------
# Función de actualización
# -----------------------
def update(frame):
    anguloV1 = frame / 200 * 2 * np.pi  # ángulo de V1
    alpha = anguloV1

    # Comprobación delta
    delta = (longitudbarra1 * math.cos(alpha))**2 + longitudbarra2**2 - longitudbarra1**2
    if delta < 0:
        delta = 0
    longitudbarra3 = longitudbarra1 * math.cos(alpha) + math.sqrt(delta)

    # Calcular gamma
    cos_gamma = (longitudbarra2**2 + longitudbarra3**2 - longitudbarra1**2) / (2 * longitudbarra2 * longitudbarra3)
    cos_gamma = min(1, max(-1, cos_gamma))
    gamma = math.acos(cos_gamma)

    # Posición punta V1
    dx1, dy1 = polar2cart(longitudbarra1, anguloV1)
    V1.set_UVC(dx1, dy1)

    # Posición punta V2
    dx2, dy2 = polar2cart(longitudbarra2, -gamma if anguloV1 < np.pi else gamma)
    V2.set_offsets([dx1, dy1])
    V2.set_UVC(dx2, dy2)

    # Actualizar pistón en punta de V2
    piston.set_data([dx1 + dx2], [dy1 + dy2])

    # Actualizar círculo en trayectoria de V1
    circle.set_data([dx1], [dy1])


    return V1, V2, piston, circle

# -----------------------
# Animación
# -----------------------
ani = FuncAnimation(fig, update, frames=200, interval=20)
plt.show()



