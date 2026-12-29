from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.circuit.library import UnitaryGate
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, plot_bloch_multivector, plot_bloch_vector
import matplotlib.pyplot as plt
import numpy as np

#QFT circuit for n qubits
n=9

from qiskit.circuit.library import QFT
qft_circ = QFT(num_qubits=n, inverse=False, do_swaps=True).decompose()

def prep_and_qft(bitstring):
    qc = QuantumCircuit(n)
    for i in range(n):
        if(bitstring[i]=='1'):
            qc.x(i)
    qc.barrier()
    full_circ = qc.compose(qft_circ)
    return full_circ

# Now to see the result

x = 2**(n-1)
bitstring = format(x, f'0{n}b')
bitstrings = [format(i, f'0{n}b') for i in range(2**n)]

#change for diff settings
checkall = False

if(checkall):
    for x in bitstrings:
        circ = prep_and_qft(x)
        final_state = Statevector(circ)
        print("QFT applied on ",x)
        plot_bloch_multivector(final_state,title = x)
        plt.show()
else:
    circ = prep_and_qft(bitstring)
    final_state = Statevector(circ)
    print("QFT applied on ",bitstring)
    plot_bloch_multivector(final_state,title = bitstring)
    plt.show()

