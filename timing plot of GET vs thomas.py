# ============================================================
# FILE : timing plot of GET vs thomas.py
# KAAM : Thomas (O(N)) vs Gaussian elimination (O(N^3)) — speed + accuracy compare
#
# KEY FORMULAS & CONCEPTS:
#   - Time complexity: Thomas = O(N), Gaussian = O(N^3)
#   - Speedup = slow_time / fast_time (higher = faster algorithm)
#   - Error = max(|solver_result - numpy_result|) — numpy is reference
#   - t * 1e3 = convert seconds to milliseconds for display
#   - log-log plot slope = complexity exponent (Thomas ~1, Gaussian ~3)
#
# FLOW :
#   1. random_system(N)          -> ek random system, dono solvers ko SAME
#   2. thomas_time / gaussian_time -> reps baar chalao, average time
#      (numpy bhi __main__ loop mein reps ke saath time hota hai)
#   3. __main__ loop                -> har size pe timing + teeno solvers
#      se solve + max_diff se numpy se compare (accuracy check)
#   4. pandas DataFrame + plot_results -> graphs -> PNG + CSV + table image
#
# IMPORTANT :
#   - solvers input in-place modify karte hain -> har rep pe fresh copy
#   - functions tuple return karte hain -> l, m, u, r, _, _, _ = ... (_ = discard)
#   - perf_counter() = accurate timer (time.time() nahi)
#   - numpy np.linalg.solve = reference — error ~1e-16 matlab sahi answer
#   - diagonal dominant (main 4-6, off +-1) -> zero pivot nahi aayega
#   - log-log plot slope = complexity (Thomas ~1, Gaussian ~3)
#
# OUTPUT : console table + benchmark_results.csv + timing_GET_vs_thomas.png
#          + results_table.png (DataFrame ki image)
# RUN    : python "timing plot of GET vs thomas.py"
# ============================================================

import time
import random
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statistics

import thomas_algorithm_optimized_ai_assistance as thomas
import linear_equation_solver_optimized as gaussian

random.seed(42)

# ============================================================
# random_system — ek random tridiagonal system banata hai
# return: lower, main, upper (thomas ke liye) + AUG (gaussian ke liye)
# same system dono ko milta hai — fair comparison ke liye
# ============================================================
def random_system(N, cols_B=1):
    # teeno diagonals — simple loops se
    lower = []
    for i in range(N - 1):
        lower.append(random.uniform(-1, 1)) # lower diagonal

    main = []
    for i in range(N):
        main.append(random.uniform(4, 6))   # dominant diagonal — zero pivot nahi aayega

    upper = []
    for i in range(N - 1):
        upper.append(random.uniform(-1, 1)) # upper diagonal

    # rhs — N rows × cols_B columns ki nested list
    rhs = [] # list of lists
    for i in range(N): # N rows
        row = [] # empty row
        for j in range(cols_B): # cols_B columns
            row.append(random.uniform(-10, 10)) # random value between -10 and 10
        rhs.append(row)

    # gaussian ke liye dense matrix [A | b] — har row manually banao
    AUG = []
    for i in range(N): # N rows
        row = [0.0] * (N + cols_B)         # N columns + RHS columns
        row[i] = main[i]                  # diagonal element
        if i > 0:
            row[i - 1] = lower[i - 1]     # left neighbor (lower diagonal)
        if i < N - 1:
            row[i + 1] = upper[i]         # right neighbor (upper diagonal)
        for j in range(cols_B):
            row[N + j] = rhs[i][j]        # RHS columns end mein
        AUG.append(row)

    return lower, main, upper, rhs, AUG


# ============================================================
# thomas_time — reps baar chalao, har rep pe fresh copy
# kyunki solver input ko in-place modify karta hai
# ============================================================
def thomas_time(N, cols_B, lower, main, upper, rhs, reps):
    times = []
    for _ in range(reps): # reps times
        l = lower[:]              # lower diagonal ki copy 
        m = main[:]             # main diagonal ki copy      
        u = upper[:]             # upper ki copy    
        r = [row[:] for row in rhs]      # nested list ki deep copy
        start = time.perf_counter() # 
        thomas.forward_elimination(l, m, u, r, N, cols_B) 
        thomas.backward_substitution(l, m, u, r, N, cols_B, 0)
        end = time.perf_counter()
        times.append(end - start)
    return statistics.mean(times)


# ============================================================
# gaussian_time — same logic, gaussian solver ke liye
# ============================================================
def gaussian_time(N, cols_B, AUG, reps): # reps baar chalao, har rep pe fresh copy
    times = [] # har rep ka time store karega
    for _ in range(reps): # reps times
        A = [row[:] for row in AUG]      # deep copy — elimination_process in-place modify karta hai
        start = time.perf_counter() # start time
        A, _ = gaussian.forward_elimination(A) # forward elimination
        gaussian.back_substitution(A, cols_B) # back substitution
        end = time.perf_counter()
        times.append(end - start) # end time - start time
    return statistics.mean(times) # average time


# ============================================================
# reps_for — chhote N pe zyada reps, bade N pe kam
# (bade N pe ek run hi seconds leta hai)
# ============================================================
def reps_for(N): # N ke hisab se reps return karega
    if N <= 100: # 
        return 5
    return 2


# ============================================================
# max_diff — do solutions ka maximum difference nikalta hai
# agar diff ~0 hai toh dono sahi answer de rahe hain
# ============================================================
def max_diff(x1, x2, N, cols_B): # x1, x2 dono solutions
    diff = 0.0 # maximum difference
    for i in range(N): # for each row
        for j in range(cols_B): # for each column
            error = abs(x1[i][j] - x2[i][j]) # absolute difference
            if error > diff: # if error is greater than diff
                diff = error # update diff
    return diff


# ============================================================
# plot_results — DataFrame se timing ka graph
# left: linear scale, right: log-log (slope se complexity dikhti hai)
# ============================================================
def plot_results(df):
    sizes = df["N"].tolist() # matrix sizes
    t_thomas = df["thomas_time"].tolist() # thomas solve time
    t_gauss = df["gaussian_time"].tolist() # gaussian solve time
    numpy_time = df["numpy_time"].tolist() # numpy solve time
    
    

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # left graph — linear scale
    # NOTE: t * 1e3 = seconds ko milliseconds mein convert karna (1 second = 1000 ms)
    ax1.plot(sizes, [t * 1e3 for t in t_thomas], "o-", label="Thomas (O(N))")
    ax1.plot(sizes, [t * 1e3 for t in t_gauss], "s-", label="Gaussian Elimination (O(N^3))")
    ax1.plot(sizes, [t * 1e3 for t in numpy_time], "^-", label="NumPy (O(N^3))")
    ax1.set_xlabel("Matrix size N")
    ax1.set_ylabel("Solve time (ms)")
    ax1.set_title("Solve time vs matrix size")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # right graph — log-log scale, slope ~ complexity
    # NOTE: log-log plot mein slope se time complexity pata chalti hai
    # Thomas slope ~1 (O(N)), Gaussian slope ~3 (O(N^3))
    ax2.loglog(sizes, [t * 1e3 for t in t_thomas], "o-", label="Thomas")
    ax2.loglog(sizes, [t * 1e3 for t in t_gauss], "s-", label="Gaussian Elimination")
    ax2.loglog(sizes, [t * 1e3 for t in numpy_time], "^-", label="NumPy")
    ax2.set_xlabel("Matrix size N")
    ax2.set_ylabel("Solve time (ms)")
    ax2.set_title("Log-log view (slope ~ complexity)")
    ax2.legend()
    ax2.grid(True, which="both", alpha=0.3)

    plt.tight_layout()
    plt.savefig("timing_GET_vs_thomas.png", dpi=150)
    plt.show()


# ============================================================
# save_table_image — DataFrame ko ek PNG image mein save karta hai
# matplotlib ki table use hoti hai — koi extra library nahi chahiye
# ============================================================
def save_table_image(df):
    fig, ax = plt.subplots(figsize=(12, 4)) # figure banao
    ax.axis("off")                                   # axes chhupao — sirf table dikhegi
    table = ax.table(cellText=df.round(6).values,   # values round karke — lambi floats nahi
                     colLabels=df.columns,           # column names upar
                     loc="center", cellLoc="center") # table center mein
    table.auto_set_font_size(False) # auto font size nahi hona chahiye
    table.set_fontsize(9) # font size 9
    table.scale(1, 1.5)                             # rows thodi stretch — readable
    plt.savefig("results_table.png", dpi=150, bbox_inches="tight") # save the table
    plt.close(fig)                                  # memory free — show() nahi hai


if __name__ == "__main__":
    test_sizes = [10, 50, 100, 500,1000,1600]    # bade N pe Gaussian bahut slow hota hai
    results = []

    # har size pe: system banao → time naapo → teeno solvers se solve → numpy se compare
    for N in test_sizes:
        cols_B = 1
        lower, main, upper, rhs, AUG = random_system(N, cols_B)
        reps = reps_for(N) # this means how many times to run the solver

        # timing — dono solvers ka average time
        t_thomas = thomas_time(N, cols_B, lower, main, upper, rhs, reps) # this means average time for thomas solver
        t_gauss = gaussian_time(N, cols_B, AUG, reps) # this means average time for gaussian solver

        # correctness — same system teeno tarike se solve karo
        # thomas se solve (solution r mein hi aata hai — in-place)
        l, m, u = lower[:], main[:], upper[:] # deep copy
        r = [row[:] for row in rhs] # deep copy
        thomas.forward_elimination(l, m, u, r, N, cols_B) # forward elimination
        thomas.backward_substitution(l, m, u, r, N, cols_B, 0) # backward substitution
        x_thomas = r # solution

        # gaussian se solve (solution nayi list mein aata hai — isliye unpack zaroori)
        A = [row[:] for row in AUG] # deep copy
        A, _ = gaussian.forward_elimination(A) # forward elimination
        x_gauss, _ = gaussian.back_substitution(A, cols_B) # backward substitution
    #=============================================================
    # numpy solve
    #=============================================================
        # numpy se solve — ye "sahi jawab" hai, isse compare karenge
        A_np = np.array([row[:N] for row in AUG]) # coefficient matrix
        b_np = np.array([row[N:] for row in AUG]) # right hand side

        # numpy ka bhi time — reps baar chala ke average lo (baaki solvers jaisa)
        times = [] # list to store the time
        for _ in range(reps): # run the solver reps times
            start = time.perf_counter() # start time
            np.linalg.solve(A_np, b_np) # solve the system
            times.append(time.perf_counter() - start) # append the time
        numpy_time = statistics.mean(times) # average time

        # solution ek baar banao (har rep pe same aata hai)
        x_numpy = np.linalg.solve(A_np, b_np)

    #=============================================================
    # error calculation
    #=============================================================


        # dono solvers ka numpy se error
        thomas_err = max_diff(x_thomas, x_numpy, N, cols_B) # error for thomas solver
        gaussian_err = max_diff(x_gauss, x_numpy, N, cols_B) # error for gaussian solver

    #=============================================================
    # speedup calculation
    #=============================================================

        # speedup formulas:
        # thomas_vs_gauss = Gaussian time / Thomas time
        #   = kitna faster hai Thomas compared to Gaussian (higher = better for Thomas)
        # gauss_vs_numpy = Gaussian time / NumPy time
        #   = Gaussian kitna slow hai NumPy se (higher = Gaussian slower)
        # thomas_vs_numpy = Thomas time / NumPy time
        #   = Thomas kitna slow hai NumPy se (lower = Thomas faster)
        
        # agar time 0 hai toh division by zero avoid karne ke liye 0.0 return karo
        thomas_vs_gauss = t_gauss / t_thomas if t_thomas > 0 else 0.0  # Thomas vs Gaussian speedup
        gauss_vs_numpy = t_gauss / numpy_time if numpy_time > 0 else 0.0  # Gaussian vs NumPy comparison
        thomas_vs_numpy = t_thomas / numpy_time if numpy_time > 0 else 0.0  # Thomas vs NumPy comparison
        

    #=============================================================
    # results append
    #=============================================================
        results.append({ # append the results to the list
            "N": N, # number of equations
            "thomas_time": t_thomas, # time for thomas solver
            "gaussian_time": t_gauss, # time for gaussian solver
            "numpy_time": numpy_time, # time for numpy solver
            "thomas_vs_gauss": thomas_vs_gauss, # thomas gaussian se kitna fast
            "thomas_err": thomas_err, # error for thomas solver
            "gaussian_err": gaussian_err, # error for gaussian solver
            "gauss_vs_numpy": gauss_vs_numpy, # gaussian numpy se kitna slow
            "thomas_vs_numpy": thomas_vs_numpy # thomas numpy se kitna slow
        })
        # print results with formatting:
        # *1e3 = seconds to milliseconds
        # :10.4f = 10 characters wide, 4 decimal places
        # :8.1f = 8 characters wide, 1 decimal place
        print(f"N={N:4d}  Thomas={t_thomas*1e3:10.4f} ms   " # print the results
              f"Gaussian={t_gauss*1e3:12.2f} ms   " # print the results
              f"NumPy={numpy_time*1e3:10.4f} ms   " # print the results
              f"thomas_vs_gauss={thomas_vs_gauss:8.1f}x   " # print the results
              f"thomas_err={thomas_err:.2e}  gauss_err={gaussian_err:.2e}") # print the results

    df = pd.DataFrame(results) #
#=================================================================
# 
    
    # create a dataframe
    print("\n===== Results (pandas DataFrame) =====") # print the results
    print(df.round(6)) # print the results
    df.to_csv("benchmark_results.csv", index=False)   # Excel/report ke liye save
    save_table_image(df)      # pehle table image — plt.show() baad mein block karta hai
    plot_results(df) # plot the results
