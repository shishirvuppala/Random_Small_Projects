from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.circuit.library import UnitaryGate
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, plot_bloch_multivector, plot_bloch_vector
import matplotlib.pyplot as plt
import numpy as np


qc = QuantumCircuit(2,2)

#prepare bell state
qc.h(0)
qc.cx(0,1)

#Alice encoding funtion -- as you can see only qubit 0(alice's qubit) is being affected 
def aliceEnconder(qc,message):
    if(message=='00'):
        pass
    elif(message=='01'):
        qc.z(0)
    elif(message=='10'):
        qc.x(0)
    elif(message=='11'):
        iY_matrix=np.array([[0, -1], [1, 0]])
        iY_gate = UnitaryGate(iY_matrix, label="iY")
        qc.append(iY_gate,[0])
    qc.barrier()

message = "01" #change this to see different versions
aliceEnconder(qc,message)

#Now Bob will decode the message
qc.cx(0,1)
qc.h(0)
qc.measure([0,1],[0,1])

sim = AerSimulator()
job = sim.run(qc,shots=1024)
results = job.result()
counts = results.get_counts()

print(counts)
plot_histogram(counts)
