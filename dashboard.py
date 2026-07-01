import streamlit as st
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

st.title("Simple Qiskit Quantum Dashboard")
st.write("This dashboard runs a 2-qubit entanglement circuit and displays the measurement results.")

shots = st.slider("Number of shots", min_value=100, max_value=5000, value=1000, step=100)

qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

st.subheader("Quantum Circuit")
st.code(qc.draw(output="text"), language="text")

simulator = AerSimulator()
job = simulator.run(qc, shots=shots)
result = job.result()
counts = result.get_counts()

st.subheader("Measurement Results")
st.write(counts)

fig = plot_histogram(counts)
st.pyplot(fig)

st.write("The circuit prepares a Bell state (entangled qubits) and measures the classical outcomes. You should see mostly `00` and `11`.")
