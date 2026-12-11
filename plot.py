import numpy as np
import matplotlib.pyplot as plt

def get_input():
    K = float(input("Enter the value of K(unit W/m.K): ")) # W/m.K # thermal conductivity of the material
    A = float(input("Enter the value of A(unit m^2): ")) # m^2 # wire cross sectional area
    L = float(input("Enter the value of L(unit m): ")) # m # wire length
    T_hot = float(input("Enter the value of T_hot(unit K): ")) # K # hot temperature
    T_cold = float(input("Enter the value of T_cold(unit K): ")) # K # cold temperature
    position = float(input("Enter the position (m): "))
    return K, A, L, T_hot, T_cold, position



def heat_rate(K, A, L, T_hot, T_cold):
    Q = K * A * (T_hot - T_cold) / L # Q is the heat transfer rate
    print("The heat transfer rate is:", Q, "W") # print the heat transfer rate
    return Q


def temperature_on_point(K, A, L, T_hot, T_cold, position):

    T = T_hot - (T_hot - T_cold) * position / L # T is the temperature at point x
    print("The temperature at point ", position, " m is:", T, "K") # print the temperature at point x
    return T


def thermal_resistance(K, A, L):
    R = L / (K * A)
    print("The thermal resistance is:", R, "K/W")
    return R

def heat_flux(K, A, L, T_hot, T_cold):
    q = K * (T_hot - T_cold) / L    # A cancel ho gaya
    print("The heat flux is:", q, "W/m^2")
    return q




def graph_of_temerature_vs_position(K, A, L, T_hot, T_cold):
    n = np.linspace(0, L, 100)
    T = T_hot - (T_hot - T_cold) * n / L
    plt.plot(n, T)
    plt.xlabel("Length (m)")
    plt.ylabel("Temperature (K)")
    plt.title("Temperature Distribution")
    plt.grid(True)
    plt.savefig("temperature_distribution.png", dpi=150, bbox_inches="tight")
    #plt.show()

if __name__ == "__main__":
    K, A, L, T_hot, T_cold , position = get_input()
    
    heat_rate(K, A, L, T_hot, T_cold)
    temperature_on_point(K, A, L, T_hot, T_cold , position)
    thermal_resistance(K, A, L)
    heat_flux(K, A, L, T_hot, T_cold)
    want_to_see_graph = input("Do you want to see the graph? (y/n): ")
    if want_to_see_graph == "y":
        graph_of_temerature_vs_position(K, A, L, T_hot, T_cold)
    else:
        print("Thank you for using the program!")
        exit()




