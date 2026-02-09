from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import random
import matplotlib.pyplot as plt

# -----------------------------
# PARAMETERS
# -----------------------------
shots = 1024

# -----------------------------
# BUILD CIRCUIT
# -----------------------------
qc = QuantumCircuit(3, 3)

# 1️⃣ Create GHZ state (logical qubit encoding)
qc.h(0)
qc.cx(0, 1)
qc.cx(0, 2)

qc.barrier()

# 2️⃣ Simulate random physical error
error_qubit = random.choice([0, 1, 2])

# Simulate bit-flip error
qc.x(error_qubit)

qc.barrier()

# 3️⃣ Measure all qubits
qc.measure([0, 1, 2], [0, 1, 2])

# -----------------------------
# RUN SIMULATION
# -----------------------------
backend = Aer.get_backend("aer_simulator")
job = backend.run(qc, shots=shots)
result = job.result()
counts = result.get_counts()

# -----------------------------
# OUTPUT
# -----------------------------
print("Injected error on qubit:", error_qubit)
print("Measurement Results:")
print(counts)

plot_histogram(counts)
plt.show()

logical_bit = majority_vote
def logical_decode(bitstring):
    return 1 if bitstring.count("1") > 1 else 0

logical_results = []
for bitstring, count in counts.items():
    logical = logical_decode(bitstring)
    logical_results += [logical] * count

print("Logical random bits sample:", logical_results[:20])