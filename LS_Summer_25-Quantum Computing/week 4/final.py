from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.circuit.library import UnitaryGate, MCXGate, QFT
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, plot_bloch_multivector, plot_bloch_vector
import matplotlib.pyplot as plt
import numpy as np
from math import floor, pi, sqrt, ceil, log2
from qiskit import transpile
import random
from fractions import Fraction

def gcd_computer(a,b):
    while(b != 0):
        a , b = b, a % b
    return a

N = 15
n = ceil_log2 = ceil(log2(N))

#Quantum Circuit builder
def c_amod15(a, power): #IBM version
    if a not in [2, 7, 8, 11, 13]:
        raise ValueError("'a' must be 2, 7, 8, 11, or 13 for N = 15")
    qc = QuantumCircuit(4)
    for _ in range(power):
        if a in [2, 13]:
            qc.swap(0, 1)
            qc.swap(1, 2)
            qc.swap(2, 3)
        elif a in [7, 8]:
            qc.swap(2, 3)
            qc.swap(1, 2)
            qc.swap(0, 1)
        elif a == 11:
            qc.swap(1, 3)
            qc.swap(0, 2)
        if a in [7, 11, 13]:
            for q in range(4):
                qc.x(q)
    U = qc.to_gate()
    U.name = f"{a}^{power} mod 15"
    return U.control(1)

def get_period(a):
    qc = QuantumCircuit(n+n+1,n) #add one bit for grover algorithm phase flipping
    qc.h(list(range(n)))
    qc.x(2*n)
    qc.h(2*n)
    #oracle
    qc.barrier()
    qc.x(2*n-1)
    for i in range(n):
        U_contr = c_amod15(a, 2**i)
        ran = [n-1-i] + list(range(n, 2 * n))
        qc.append(U_contr, ran)
    qc.barrier()
    #now we shall use grovers algorithm instead of QFT to find period by amplyfying their amplitude, 1 iteration is ideal in this case(easy to prove)
    qc.x([4,5,6])
    qc.mcx([4,5,6,7],8)
    qc.x([4,5,6])
    for i in range(n):
        U_contr = c_amod15(a, 2**i)
        ran = [n-1-i] + list(range(n, 2 * n))
        qc.append(U_contr.inverse(), ran)
    qc.x(2*n-1)
    qc.barrier()
    #diffusion
    qc.h([0,1,2,3])
    qc.x([0,1,2,3])

    qc.h(3)
    qc.mcx([0,1,2],3)
    qc.h(3)
    
    qc.x([0,1,2,3])
    qc.h([0,1,2,3])
    #measuring
    qc.measure([3,2,1,0],range(4))
    #qc.draw("mpl")
    #plt.show()
    sim = AerSimulator()
    tqc = transpile(qc, sim)
    job = sim.run(tqc, shots=10000)
    result = job.result()
    counts = result.get_counts()
    #plot_histogram(counts)
    #plt.show()
    #now find the period in same way as before
    while(True):
        key = random.choice(list(counts.keys()))
        number = int(key, 2)
        frac = Fraction(number/2**n).limit_denominator(N)
        r = frac.denominator
        if (a**r % N == 1):
            return frac.denominator


def factorise():
    while(True):
        a = 7
        if(gcd_computer(a,N)>1):
            x = gcd_computer(a,N)
            y = int(N/gcd_computer(a,N))
            print("Factors of N are",x,y)
            break
        elif(a==1 or a==N-1 or a==4):
            continue
        else:
            r = get_period(a)
            if(r%2 == 1):
                continue
            X = a**(r/2)
            if((X + 1 ) % N == 0):
                continue
            x = gcd_computer(X-1,N)
            y = gcd_computer(X+1,N)
            print("Factors of N are",x,y)
            break

factorise()