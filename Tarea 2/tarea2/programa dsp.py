try:
    import numpy as np
    import matplotlib.pyplot as plt
    import mplcursors

    import cmath
except ModuleNotFoundError:
    import os

    os.system("pip install -r ./requirements.txt")


# Constants
J = 1j


def calculate_fourier_aks(signal, time):
    N = len(signal)
    aks = []
    for k in range(N):
        sum_complex = 0 + 0j
        omega_sub_0 = (2 * cmath.pi) / N
        
        for n_val,x_n in zip(time,signal):
            exponente = -J * k * omega_sub_0 * n_val
            complex = x_n * cmath.exp(exponente)
            sum_complex += complex
        
        ak = sum_complex * (1 / N)
        aks.append(ak) 
    return aks
    


def read_signal_vs_time_file(file_path):

    data = np.genfromtxt(file_path, delimiter=",")

    return data[0], data[1]


def plot_signal_vs_time(signal, time, block=False):

    plt.xlabel("n")
    plt.ylabel("x[n]")
    plt.plot(time, signal, ".", label="x[n]")

    plt.grid(True)
    plt.legend()

    mplcursors.cursor(hover=True)

    plt.show(block=block)


def plot_fourier_aks(aks, block=True):

    K = np.linspace(0, len(aks) - 1, len(aks))

    aks_mag = np.absolute(aks)
    aks_phase = np.angle(aks)
    aks_real = np.real(aks)
    aks_imag = np.imag(aks)

    fig, axs = plt.subplots(2, 2)

    axs[0, 0].plot(K, aks_mag, ".")
    axs[0, 0].set_ylabel("|ak|")
    axs[0, 0].grid(True)

    axs[0, 1].plot(K, aks_phase, ".")
    axs[0, 1].set_ylabel("/_ak")
    axs[0, 1].grid(True)

    axs[1, 0].plot(K, aks_real, ".")
    axs[1, 0].set_ylabel("Re[ak]")
    axs[1, 0].grid(True)

    axs[1, 1].plot(K, aks_imag, ".")
    axs[1, 1].set_ylabel("Im[ak]")
    axs[1, 1].grid(True)

    fig.tight_layout()
    mplcursors.cursor(hover=True)
    plt.show(block=block)


if __name__ == "__main__":

    signal, time = read_signal_vs_time_file("./pulse.csv")
    #signal, time = read_signal_vs_time_file("./symmetrical_centered_pulse.csv")

    plot_signal_vs_time(signal, time)

    aks = calculate_fourier_aks(signal, time)

    plot_fourier_aks(aks)
