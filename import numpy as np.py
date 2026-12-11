import numpy as np 
import matplotlib.pyplot as plt
import pandas as pd

x = np.linspace(0, 10, 10)
print(x) # grid nodes banane ke liye

T = np.zeros(10)
print(T) # temperature array banane ke liye

b = 2 * np.ones(10)
print(b) # right hand side banane ke liye

T[1: -1] # forward / backward sweep ke liye

A = np.asmatrix() # matrix banane ke liye
print(A)

t = th + (tc - th ) * x / L # temperature profile
print(t)

np.max # maximum value
np.min # minimum value
np.abs # absolute value
np.allclose(T , T_ref) # check if two arrays are close
 
np.random.default_rng() # random number generator

np.diag() # diagonal matrix

np.linalg.solve() # solve linear system
np.linalg.norm() # norm of a matrix
# (a@X - b)

fig, ax = plt.subplots()

ax.plot(x, T , label='analytical')
ax.plot(x, T_num , label='numerical')
ax.legend() # legend to distinguish between analytical and numerical
ax.set_xlabel('x (m)')
ax.set_ylabel('T (°C)')
ax.legend() # legend to distinguish between analytical and numerical
ax.grid(True) # grid for better readability
fig.savefig("docs/temperature_profile.png" ,dpi = 150)
ax.loglog( h , error ) # log-log plot for error analysis convergence plot
plt.close(fig)
ax.set_title('Temperature profile')

ax.loglog(n_values, t_thomas) # log-log plot for time comparison
ax.loglog(n_values, t_gauss) # log-log plot for time comparison
time_comparison = pd.DataFrame({'n_values': n_values, 't_thomas': t_thomas, 't_gauss': t_gauss}) # create a dataframe for time comparison
print(time_comparison) # print time comparison

time.perf_counter() # time taken to execute the code

