import numpy as np
from qiskit.quantum_info import SparsePauliOp, Statevector
from adiabatic import load_graph,adiabaticsolver

def solve_maxcut(filepath="graphs/graph1.txt", T=5.0, M=50, one_indexed=True):
    n, edges = load_graph(filepath, one_indexed)
    #construct both
    H0 = SparsePauliOp.from_sparse_list([("X", [i], -1.0) for i in range(n)], num_qubits=n)
    HP = SparsePauliOp.from_sparse_list([("ZZ", [u, v], w) for u, v, w in edges], num_qubits=n)

    qc = adiabaticsolver(H0, HP, T, M)
    probs = Statevector(qc).probabilities_dict()

    best_raw, best_prob = max(probs.items(), key=lambda x: x[1])
    bits = best_raw[::-1]
    cut = sum(w for u, v, w in edges if bits[u] != bits[v])
    offset = 1 if one_indexed else 0
    set_0 = [i + offset for i, b in enumerate(bits) if b == "0"]
    set_1 = [i + offset for i, b in enumerate(bits) if b == "1"]

    print(f"Best bitstring : {bits} (prob = {best_prob:.4f})")
    print(f"Max-Cut value  : {cut}")
    print(f"Partition      : {set_0} | {set_1}")
    return bits, cut, best_prob

if __name__ == "__main__":
    solve_maxcut("graphs/graph3.txt", T=5.0, M=50)