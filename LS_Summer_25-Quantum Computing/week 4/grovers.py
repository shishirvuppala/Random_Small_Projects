from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.circuit.library import UnitaryGate, MCXGate
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, plot_bloch_multivector, plot_bloch_vector
import matplotlib.pyplot as plt
import numpy as np
from math import floor, pi, sqrt
from qiskit import transpile
#Grovers Algorithm for 4 qubits

prep = QuantumCircuit(5)
prep.x(4)
prep.h([0,1,2,3,4])

#define oracle function which takes |x>|-> -> -|x>|->

oracle = QuantumCircuit(5)
oracle.mcx([0, 1, 2, 3], 4) #this is a multi control qubit gate which will flip the final qubit ONLY if all the prev ones are at 1

#diffusion operator instead of reflecting about |s> which is hard, we shall use hadamards on everthing and then reflect about |0> and then use hadamard on everything again
diffusion = QuantumCircuit(5)
diffusion.h([0,1,2,3])
diffusion.x([0,1,2,3])

diffusion.h(3)
diffusion.mcx([0,1,2],3)
diffusion.h(3)

diffusion.x([0,1,2,3])
diffusion.h([0,1,2,3])

#So implementing full grover
grover_iteration = QuantumCircuit(5)
grover_iteration.append(oracle, [0,1,2,3,4])
grover_iteration.append(diffusion, [0,1,2,3,4])

def simulategrover(k):
    qc = QuantumCircuit(5,4)
    qc.append(prep,[0,1,2,3,4])

    #we can change the value of q to be whatever feels best

    for _ in range(k):
        qc.append(grover_iteration,[0,1,2,3,4])

    #see result
    qc.measure([0, 1, 2, 3], [0, 1, 2, 3])

    sim = AerSimulator()
    tqc = transpile(qc, sim)
    result = sim.run(tqc, shots=1000).result()
    counts = result.get_counts()

    plot_histogram(counts)
    plt.show()

simulategrover(0)

simulategrover(1)

simulategrover(2)

simulategrover(3)

simulategrover(4)

simulategrover(5)