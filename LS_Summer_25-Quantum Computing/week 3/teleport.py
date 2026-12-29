from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.circuit.library import UnitaryGate, XGate, ZGate
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, plot_bloch_multivector, plot_bloch_vector
import matplotlib.pyplot as plt
import numpy as np


qc2 = QuantumCircuit(3,2)

# prepare initial state
# lets prepare to send hadamard state
qc2.h(0)


qc2.h(1)
qc2.cx(1, 2)

# Alice does her encoding part

qc2.cx(0,1)
qc2.h(0)

qc2.measure(0,0)
qc2.measure(1,1)

#Now alice will send her results to Bob

qc2.cx(1,2)
qc2.cz(0,2)

# Now Bob's qubit is the same as initial state! Lets approximately show this so the final result should have approximately equal 0's and 1's

qc2.measure(2,1)
sim = AerSimulator()
job = sim.run(qc2, shots=1000)
result = job.result()
counts = result.get_counts()

true_counts = {}

for allbits,count in counts.items():
    bit1 = allbits[1]
    if bit1 not in true_counts:
        true_counts[bit1] = 0
    true_counts[bit1] += count

print(true_counts)
plot_histogram(true_counts)