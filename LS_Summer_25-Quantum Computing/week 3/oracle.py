from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.circuit.library import UnitaryGate
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, plot_bloch_multivector, plot_bloch_vector
import matplotlib.pyplot as plt
import numpy as np

##This code implements an oracle for the fucntion f(x1,x2) = x1^x2 (^ is XOR)

qc3 = QuantumCircuit(3,3)

#Preparing initial state
qc3.h(0)
qc3.h(1)

qc3.barrier()

#Oracle 

qc3.cx(0,2)
qc3.cx(1,2)

#measure

qc3.measure([0,1,2],[2,1,0])

#Simulation now

sim = AerSimulator()
job = sim.run(qc3,shots=1000)
results = job.result()

counts = results.get_counts()

print(counts)
plot_histogram(counts)