# circuit.py - The VQE Ansatz (The Quantum Explorer)

from qiskit import QuantumCircuit

def build_vqe_ansatz(params):
    """
    The Ansatz: A parameterized circuit that explores the molecular energy landscape.
    params: [theta, phi] - The knobs we turn to find the lowest energy.
    """
    num_qubits = 2
    qc = QuantumCircuit(num_qubits)
    
    theta, phi = params
    
    # 1. Rotate the first atom (qubit 0)
    qc.ry(theta, 0)
    
    # 2. Rotate the second atom (qubit 1)
    qc.ry(phi, 1)
    
    # 3. Entangle the atoms (This represents the chemical bond between them)
    qc.cx(0, 1)
    
    # Measure to see the state
    qc.measure_all()
    
    return qc