# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import matplotlib.pyplot as plt
import numpy as np


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.

def bayes(prior, p_e_given_h, p_e_given_not_h):
    p_h_given_e = (p_e_given_h * prior) / (p_e_given_h * prior + p_e_given_not_h * (1-prior))
    return p_h_given_e

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi(bayes(0.01,0.95, 0.05))
    print_hi(bayes(0.05, 0.95, 0.05))

    result = bayes(0.01, 0.95, 0.05)
    y_target = 0.5
    x = np.linspace(0.001, 0.5, 20)
    y = np.array([bayes(xi, 0.95, 0.05) for xi in np.linspace(0.001, 0.5, 20) ])
    fig, ax = plt.subplots()
    ax.plot(x, y)
    # ax.set_xscale('log')
    ax.set_ylabel('Posterior probability')
    ax.set_xlabel('Prevalence')
    x_target = np.interp(y_target, y, x)
    ax.axhline(y_target, color='red', linestyle='--', alpha=0.5)
    ax.axvline(x_target, color='red', linestyle='--', alpha=0.5)
    plt.show()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
