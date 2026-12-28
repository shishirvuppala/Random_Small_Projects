import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate

#graph loader
def load_graph(filepath="graph.txt", one_indexed=True):
    edges = []
    with open(filepath, "r") as f:
        tokens = [line.strip().split() for line in f if line.strip()]
    
    n, m = int(tokens[0][0]), int(tokens[0][1])
    offset = 1 if one_indexed else 0

    for line in tokens[1 : m + 1]:
        u = int(line[0]) - offset
        v = int(line[1]) - offset
        w = float(line[2]) if len(line) > 2 else 1.0
        edges.append((u, v, w))
    return n, edges

#two conditions required for the ground state
# 1) It should be easy to prepare
# 2) It shouldnt commute with HP (if it did then they would share a eigenbasis and so both have same eigenvectors so problem would be solved)

# adiabaticise will try to convert from H0 to HP in T seconds with M jumps
def adiabaticsolver(H0, HP, T, M):
    # H0 - ground state HP - final problem hamiltonian T-time M-jumps
    n = HP.num_qubits
    dt = T / M
    qc = QuantumCircuit(n)
    qc.h(range(n))
    for k in range(1, M + 1):
        s = k / M
        # we have to apply the hamiltonian H_t = (1 - s) * H0 + s * HP but this is hard so instead because dt is small we can break it up into its components
        qc.append(PauliEvolutionGate(H0, time=(1-s)*dt), range(n))
        qc.append(PauliEvolutionGate(HP, time=s*dt), range(n))
    return qc

# applying a hamiltonian for time t is apllying the unitary e^-iH delta t