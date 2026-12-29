import numpy as np
import matplotlib.pyplot as plt
from qiskit.quantum_info import SparsePauliOp
from adiabatic import load_graph

def even_sector_basis(n):
    """Exact orthonormal basis Q (2^n x 2^(n-1)) for the P = +1 sector."""
    dim = 1 << n
    half = dim >> 1
    Q = np.zeros((dim, half), dtype=float)
    for z in range(half):
        Q[z, z] = 1.0 / np.sqrt(2)
        Q[(dim - 1) ^ z, z] = 1.0 / np.sqrt(2)
    return Q

def plot_energy_gap(filepath, one_indexed=True, num_points=101, save_path="energy_gap.png"):
    n, edges = load_graph(filepath, one_indexed)

    H0 = SparsePauliOp.from_sparse_list([("X", [i], -1.0) for i in range(n)], num_qubits=n).to_matrix()
    HP = SparsePauliOp.from_sparse_list([("ZZ", [u, v], w) for u, v, w in edges], num_qubits=n).to_matrix()

    Q = even_sector_basis(n)
    H0_even = np.real(Q.T @ H0 @ Q)
    HP_even = np.real(Q.T @ HP @ Q)

    s_vals = np.linspace(0.0, 1.0, num_points)
    lowest_energies = []
    gaps = []

    for s in s_vals:
        H_even = (1.0 - s) * H0_even + s * HP_even
        evals = np.linalg.eigvalsh(H_even)
        lowest_energies.append(evals[:4])
        gaps.append(evals[1] - evals[0])

    lowest_energies = np.array(lowest_energies)
    gaps = np.array(gaps)

    min_idx = np.argmin(gaps)
    s_min = s_vals[min_idx]
    delta_min = gaps[min_idx]

    print(f"Graph: {filepath} (n={n}) | Min Gap (P=+1): {delta_min:.4f} at s = {s_min:.3f}")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

    for k in range(lowest_energies.shape[1]):
        label = f"$E_{k}$" + (" (Ground)" if k == 0 else " (1st Excited)" if k == 1 else "")
        ax1.plot(s_vals, lowest_energies[:, k], lw=2 if k < 2 else 1.2, label=label)

    ax1.annotate(
        "", xy=(s_min, lowest_energies[min_idx, 1]), xytext=(s_min, lowest_energies[min_idx, 0]),
        arrowprops=dict(arrowstyle="<->", color="red", lw=1.8)
    )
    ax1.text(s_min + 0.02, 0.5 * (lowest_energies[min_idx, 0] + lowest_energies[min_idx, 1]),
             f"$\\Delta_{{min}} = {delta_min:.3f}$", color="red", fontweight="bold")
    ax1.set_title("Lowest Energy Levels ($P = +1$ Sector)")
    ax1.set_xlabel("Schedule parameter $s$")
    ax1.set_ylabel("Energy")
    ax1.legend()
    ax1.grid(alpha=0.3)

    ax2.plot(s_vals, gaps, color="#4C78A8", lw=2)
    ax2.scatter([s_min], [delta_min], color="red", zorder=5)
    ax2.annotate(
        f"$\\Delta_{{min}} = {delta_min:.3f}$\nat $s = {s_min:.2f}$",
        xy=(s_min, delta_min), xytext=(max(0.05, s_min - 0.3), delta_min + 0.25 * max(gaps)),
        arrowprops=dict(arrowstyle="->", color="red"), color="red", fontweight="bold"
    )
    ax2.set_title("Instantaneous Spectral Gap $\\Delta(s) = E_1 - E_0$")
    ax2.set_xlabel("Schedule parameter $s$")
    ax2.set_ylabel("Gap $\\Delta(s)$")
    ax2.grid(alpha=0.3)

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300)
    plt.show()

if __name__ == "__main__":
    plot_energy_gap("graphs/graph1.txt", save_path="energy_gap_easy.png")
    plot_energy_gap("graphs/graph4.txt", save_path="energy_gap_hard.png")