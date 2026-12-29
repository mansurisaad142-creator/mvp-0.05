import numpy as np
import matplotlib.pyplot as plt

#==============================
# Heat Transfer Functions
#==============================
def heat_rate(k, A, L, T_hot, T_cold):
    return k * A * (T_hot - T_cold) / L

def thermal_resistance(k, A, L):
    return L / (k * A)

def temperature_on_point(k, A, L, T_hot, T_cold, position):
    return T_hot - (T_hot - T_cold) * position / L

#==============================
# Plotting Functions
#==============================


def plot_temperature_distribution(k, A, L, T_hot, T_cold):
    x = np.linspace(0, L, 100)
    T = T_hot - (T_hot - T_cold) * x / L
    plt.plot(x, T)
    plt.xlabel("Position (m)")
    plt.ylabel("Temperature (K)")
    plt.title("Temperature Distribution")
    plt.show()