from qiskit import QuantumCircuit #builds a quantum circuit in Python

from qiskit.quantum_info import Statevector #simulates the exact quantum state locally

circuit = QuantumCircuit(1) # creates a quantum circuit with 1 qubit

circuit.h(0) # apply a Hadamard gate to qubit 0

state = Statevector.from_instruction(circuit) # simulates the exact quantum state on your normal computer

print("Probabilities:")
print(state.probabilities_dict())

print("Sample measurements:")
print(state.sample_counts(shots=1000))

print("Circuit:")
print(circuit.draw())