import numpy as np
from main import Point,Arc,Linereturner,Diagram,Line

polypoints=[
    Point(0.31,1.33-1),
    Point(-0.213,1.9906-1),
    Point(0.155,1.994-1),
    Point(0.308,2.1527-1),
    Point(0.021,2.583-1),
    Point(-0.281,2.708-1),
    Point(-0.24,2.973-1),
    Point(-0.708,2.634-1),
    Point(-1.342,1.434-1),
    Point(-0.91,0.55-1),
    Point(-1.092,0.359-1),
    Point(-1.096,0.196-1),
    Point(-0.781,0.195-1),
    Point(-0.699,0.262-1),
    Point(-0.607,0.197-1),
    Point(-0.095,0.2-1),
    Point(-0.07984,0.2365-1),
]

arc1 = Arc(Point(-0.07984,0.2365-1),Point(0.32,0.36855-1),Point(0.5513,0.6078-1))

arc2 = Arc(Point(0.5513,0.6078-1),Point(1.3971,1.3181-1),Point(0.733,2.1345-1))

arc3 = Arc(Point(0.733,2.1345-1),Point(0.648,2.054-1),Point(0.7222,1.96-1))

arc4 = Arc(Point(0.7222,1.96-1),Point(1.213,1.236-1),Point(0.53,0.81-1))

polypoints2 = [
    Point(0.53,0.81-1),
    Point(0.4928,0.7463-1),
    Point(0.448,0.768-1),
]

arc5 = Arc(Point(0.448,0.768-1),Point(0.2188,0.5072-1),Point(-0.1406,0.4234-1))

polypoints3 = [
    Point(-0.1406,0.4234-1),
    Point(-0.1023,0.3423-1),
    Point(-0.168,0.3999-1),
    Point(-0.2084,0.347-1),
    Point(-0.2111,0.404-1),
    Point(-0.27,0.37-1),
    Point(-0.2288,0.434-1),
    Point(-0.285,0.4815-1),
    Point(-0.2093,0.487-1),
    Point(-0.22,0.54-1),
    Point(-0.1775,0.5003-1),
    Point(-0.1344,0.5133-1),
    Point(-0.155,0.465-1),
    Point(-0.1189,0.4543-1)
]

arc6 = Arc(Point(-0.1189,0.4543-1),Point(0.3595,0.687-1),Point(0.31,1.33-1))

l1 = Linereturner(polypoints)
l2 = Linereturner(polypoints2)
l3 = Linereturner(polypoints3)

totaldiagram = l1 + [arc1,arc2,arc3,arc4] + l2 + [arc5,] + l3 + [arc6,]

import csv


dia = Diagram(totaldiagram)
samples = dia.samplepoints(70)

T = 1.0  # total duration of the curve (1 second for simplicity)
N = len(samples)

z = np.array([complex(p.x, p.y) for p in samples])
Z = np.fft.fft(z)

amplitudes = np.abs(Z) / N
phases = -np.angle(Z)
freqs = np.fft.fftfreq(N, d=T/N)

rows = []
for k in range(N):
    rows.append([k, amplitudes[k], freqs[k], phases[k]])

with open("desmos_fourier.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["index", "radius", "rotations_per_second", "initial_phase"])
    writer.writerows(rows)

M = 200
tran = np.arange(M)/M

def fourier_reconstruct(Z, freqs, tvals):
    N = len(Z)
    result = []

    for t in tvals:
        s = 0+0j
        for k in range(N):
            s += (Z[k]/N) * np.exp(2j * np.pi * freqs[k] * t)
        result.append(s)

    return np.array(result)

reconstructed = fourier_reconstruct(Z, freqs, tran)
xvals = reconstructed.real
yvals = reconstructed.imag

with open("desmos_polygon.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["x", "y"])
    for x, y in zip(xvals, yvals):
        writer.writerow([x, y])