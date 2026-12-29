from qiskit.quantum_info import SparsePauliOp, Statevector
from adiabatic import load_graph, adiabaticsolver

def brute_force_maxcut(n, edges):
    best_cut = -1.0
    for x in range(1 << n):
        bits = format(x, f"0{n}b")
        cut = sum(w for u, v, w in edges if bits[u] != bits[v])
        if cut > best_cut:
            best_cut = cut
    return best_cut

def test_T_sweep(filepath, T_values, dt=0.05, one_indexed=True):
    n, edges = load_graph(filepath, one_indexed)
    true_max = brute_force_maxcut(n, edges)

    H0 = SparsePauliOp.from_sparse_list([("X", [i], -1.0) for i in range(n)], num_qubits=n)
    HP = SparsePauliOp.from_sparse_list([("ZZ", [u, v], w) for u, v, w in edges], num_qubits=n)

    print(f"\nGraph: {filepath} (n={n}, m={len(edges)}, True Max-Cut = {true_max})")
    print(f"{'T':>6} | {'M':>4} | {'Argmax Cut':>10} | {'P_opt':>8} | {'Exp Cut':>8}")
    print("-" * 48)

    for T in T_values:
        M = max(10, int(round(T / dt)))
        qc = adiabaticsolver(H0, HP, T, M)
        probs = Statevector(qc).probabilities_dict()

        best_raw = max(probs, key=probs.get)
        argmax_cut = sum(w for u, v, w in edges if best_raw[::-1][u] != best_raw[::-1][v])

        p_opt = 0.0
        exp_cut = 0.0
        for raw, p in probs.items():
            bits = raw[::-1]
            c = sum(w for u, v, w in edges if bits[u] != bits[v])
            exp_cut += p * c
            if abs(c - true_max) < 1e-6:
                p_opt += p

        print(f"{T:6.2f} | {M:4d} | {argmax_cut:10.2f} | {p_opt:8.4f} | {exp_cut:8.2f}")

if __name__ == "__main__":
    T_vals = [0.2, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0]
    test_T_sweep("graphs/graph4.txt", T_vals)