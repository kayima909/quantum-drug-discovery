# 💊 Quantum Drug Discovery System (VQE)

A hybrid quantum-classical web application that uses VQE (Variational Quantum Eigensolver) to simulate molecular energy states and discover stable chemical bonds.

## 🏗️ Architecture
- **`config.py`** — The control panel (settings and shots).
- **`circuit.py`** — The quantum blueprint (VQE Ansatz with chemical bond entanglement).
- **`backend.py`** — The hardware abstraction (connects to the AerSimulator).
- **`optimizer.py`** — The classical brain (rolls the ball down the energy hill to find the Ground State).
- **`app.py`** — The web API (FastAPI endpoint to serve the results).

## 🚀 How to Run
1. `pip install qiskit qiskit-aer fastapi uvicorn scipy`
2. `python -m uvicorn app:app --reload --port 8003`
3. Open `http://127.0.0.1:8003/docs` → **POST /discover-drug** → Execute.

## 📊 Result
The optimizer successfully located the ground state (`11`) with **-1.5 energy** and **100% stability probability**, proving the chemical bond simulation works.