import numpy as np
import matplotlib.pyplot as plt
import scipy.special as spl

def plot_distros(no_of_trials, p_success, lim1, lim2):
    q = 1-p_success

    # binomial distro
    binomial_distro = []
    for i in range(no_of_trials + 1):
        probX = spl.comb(no_of_trials, i) * p_success**i * q**(no_of_trials-i)
        binomial_distro.append(probX)

    # normal distro
    mean_ = no_of_trials*p_success
    standard_deviation = np.sqrt(no_of_trials*p_success*q)
    print('mean: ', mean_)
    print('standard_deviation: ', standard_deviation)

    X =np.arange(lim1, no_of_trials, 0.01)
    normal_distro = (1/(standard_deviation*np.sqrt(2*np.pi))) * np.exp(-((X-mean_)**2)/(2*standard_deviation**2))

    plt.plot(binomial_distro, label = "binomial")
    plt.plot(X, normal_distro, label = "normal")
    plt.legend()
    plt.xlim(lim1, lim2)
    plt.show()


plot_distros(100, 0.5, 0, 100)

# plot_distros(30, 0.5,  0, 30)
#
# plot_distros(10, 0.5,  0, 10)
#
# plot_distros(5, 0.5,  0, 5)

# poisson
plot_distros(30, 0.02,  -5, 5)