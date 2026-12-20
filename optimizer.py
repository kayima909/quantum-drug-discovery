# optimizer.py - The Classical Brain (Finding the Valley)

import numpy as np
from scipy.optimize import minimize
from circuit import build_vqe_ansatz
from backend import get_backend

# The Energy Landscape (The Hills and Valleys)
# In real chemistry, this is calculated from complex Pauli operators.
# Here, we map the quantum states directly to energy levels to show the concept.
# -1.5 is the deepest valley (the stable molecule / Ground State)
MOLECULE_ENERGY_MAP = {
    '00': 0.0,   # Neutral state
    '11': -1.5,  # THE VALLEY: The stable chemical bond (Ground State)
    '01': 1.0,   # The Hill: Unstable
    '10': 1.0    # The Hill: Unstable
}

def get_expected_energy(params):
    """
    The Altitude Checker: Runs the circuit and calculates the average energy.
    """
    # 1. Build circuit with current knobs
    circuit = build_vqe_ansatz(params)
    
    # 2. Run on quantum computer
    backend = get_backend()
    job = backend.run(circuit, shots=4096) # More shots for better accuracy
    counts = job.result().get_counts()
    
    # 3. Calculate expected energy
    total_shots = sum(counts.values())
    expected_energy = 0.0
    
    for state, count in counts.items():
        state_2bit = state[-2:] # Get the last 2 bits
        probability = count / total_shots
        energy = MOLECULE_ENERGY_MAP.get(state_2bit, 0.0)
        expected_energy += probability * energy
        
    return expected_energy

def optimize_molecule():
    """
    The Game Loop: Rolls the ball down the hill to find the lowest energy.
    """
    print("🔄 Starting VQE Optimization (Rolling the ball down the hill...)")
    
    # Initial random knobs [theta, phi]
    initial_params = np.random.uniform(0, 2 * np.pi, 2)
    
    # The Classical Optimizer plays the game 20 times
    result = minimize(
        fun=get_expected_energy, 
        x0=initial_params, 
        method='COBYLA', 
        options={'maxiter': 20} 
    )
    
    best_params = result.x
    lowest_energy = result.fun
    
    print(f"✅ Lowest energy found (Ground State): {lowest_energy:.4f}")
    
    # Run final circuit with the best knobs
    final_circuit = build_vqe_ansatz(best_params)
    backend = get_backend()
    final_counts = backend.run(final_circuit, shots=4096).result().get_counts()
    
    # Find the most frequent state (The Winner)
    best_state = max(final_counts, key=final_counts.get)
    
    return {
        "ground_state_energy": lowest_energy,
        "most_probable_state": best_state,
        "probability_of_stability": f"{(final_counts[best_state] / 4096) * 100:.1f}%",
        "algorithm": "VQE (Variational Quantum Eigensolver)"
    }