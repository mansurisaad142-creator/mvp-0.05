# steady state testing
import numpy as np
import matplotlib.pyplot as plt

def  steady_state_K( tc, th, q_dot, k, L): # steady state temperature distribution
    
    # ============================================================
    # STEADY STATE HEAT CONDUCTION FORMULA
    # ============================================================
    # Formula: T(x) = tc + (th - tc)*(x/L) + (q_dot/(2*k))*x*(L - x)
    # 
    # Yeh 1D steady-state heat equation ka analytical solution hai
    # with uniform heat generation q_dot
    #
    # PARAMETERS:
    #   tc    = cold temperature at x=0 (boundary condition)
    #   th    = hot temperature at x=L (boundary condition)
    #   q_dot = heat generation rate per unit volume (W/m³)
    #   k     = thermal conductivity of material (W/(m·K))
    #   L     = length of the rod/wire (m)
    #   x     = position along the length, range: 0 to L (m)
    #
    # FORMULA BREAKDOWN:
    #   Term 1: tc
    #     = base temperature (cold boundary value)
    #
    #   Term 2: (th - tc)*(x/L)
    #     = linear temperature gradient from cold to hot
    #     = temperature change due to boundary conditions only
    #     = at x=0: 0 (cold), at x=L: (th-tc) (hot)
    #
    #   Term 3: (q_dot/(2*k))*x*(L - x)
    #     = parabolic term due to internal heat generation
    #     = d^2T/dx^2 = -q_dot/k
    #     = temperature rise from heat generation inside the rod
    #     = maximum at x=L/2 (center), zero at boundaries
    #     = represents heat flowing out from both ends
    #
    # PHYSICAL INTERPRETATION:
    #   - Without heat generation (q_dot=0): linear temperature profile
    #   - With heat generation: parabolic profile (hotter in center)
    #   - Heat flows from center to both ends (cold boundaries)
    #
    # RETURNS:
    #   lambda function that takes x position and returns temperature T(x)
    # ============================================================
    
    
    return lambda x: tc + (th - tc)*(x/L) + (q_dot/(2*k))*x*(L - x)
    # yahan par x ki range 0 to L hogi
    # tc mean cold temperature      
    # th mean hot temperature
    # q_dot mean heat generation
    # k mean thermal conductivity
    # L mean length
    # x is the position
    # is formula ka use steady state temperature distribution ke liye hota hai
def  graph(tc, th, q_dot, k, L , x):
    x = np.linspace(0, L, 100)
    T = steady_state_K(tc, th, q_dot, k, L)(x)
    plt.plot(x, T)
    plt.xlabel("x")
    plt.ylabel("T")
    plt.title("Steady State Temperature Distribution")
    plt.grid(True)
    plt.show()

graph(4,300,1000,10,10 ,5)