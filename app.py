from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


def build_bell_circuit():
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])
    return qc


def run_circuit(qc, shots=1000):
    simulator = AerSimulator()
    job = simulator.run(qc, shots=shots)
    result = job.result()
    return result.get_counts()


def main():
    qc = build_bell_circuit()
    print("Quantum Circuit:")
    print(qc.draw())

    counts = run_circuit(qc, shots=1000)
    print("\nMeasurement results:", counts)

    fig = plot_histogram(counts)
    fig.suptitle('Bell State Measurement Histogram')
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    main()