# qiskit-starter

A tiny starter project that builds a one-qubit quantum circuit with [Qiskit](https://www.ibm.com/quantum/qiskit) and simulates it locally on your normal computer — no quantum hardware required.

## Requirements

- **Python 3.12** (any 3.9+ should work, but this project was set up with 3.12).
  Check what you have with `python --version` (or `python3 --version`).
- If you don't have Python, download it from [python.org/downloads](https://www.python.org/downloads/).

## Setup

We use a **virtual environment** (venv) — an isolated folder that keeps this project's
packages separate from the rest of your system. The steps differ slightly per platform.

### Windows

```powershell
# From the project folder (qiskit-starter)

# 1. Create the virtual environment
python -m venv .venv

# 2. Activate it
.venv\Scripts\activate

# 3. Upgrade pip and install Qiskit
python -m pip install --upgrade pip
pip install qiskit
```

> If PowerShell blocks activation with a script-execution error, run this once,
> then try activating again:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

### macOS (and Linux)

```bash
# From the project folder (qiskit-starter)

# 1. Create the virtual environment
python3 -m venv .venv

# 2. Activate it
source .venv/bin/activate

# 3. Upgrade pip and install Qiskit
python -m pip install --upgrade pip
pip install qiskit
```

When the environment is active, your terminal prompt shows `(.venv)`.
To leave it later, run `deactivate`.

## Running the code

With the virtual environment activated:

```bash
python intro_qiskit.py
```

You should see output similar to:

```
Probabilities:
{'0': 0.4999999999999999, '1': 0.4999999999999999}
Sample measurements:
{'0': 501, '1': 499}
Circuit:
   ┌───┐
q: ┤ H ├
   └───┘
```

(The sample measurement counts will vary slightly each run — that's the point.)

## What the code does

The script in [intro_qiskit.py](intro_qiskit.py) demonstrates **quantum superposition**
using a single qubit:

1. **Build a circuit** — `QuantumCircuit(1)` creates a circuit with one qubit. A qubit
   starts in the state `0`.

2. **Apply a Hadamard gate** — `circuit.h(0)` applies a *Hadamard gate* to the qubit.
   This puts it into an equal **superposition**: it's now `0` and `1` at the same time,
   each with a 50% chance of being measured.

3. **Simulate the state** — `Statevector.from_instruction(circuit)` calculates the exact
   quantum state on your normal (classical) computer, so no real quantum hardware is needed.

4. **Print the results**:
   - `state.probabilities_dict()` shows the theoretical probability of measuring `0` vs `1`
     (≈ 50/50).
   - `state.sample_counts(shots=1000)` simulates measuring the qubit 1000 times and reports
     how often each outcome actually occurred.
   - `circuit.draw()` prints an ASCII diagram of the circuit (the `H` box is the Hadamard gate).

## Project files

| File | Purpose |
| --- | --- |
| `intro_qiskit.py` | The example script described above. |
| `.venv/` | The local virtual environment (ignored by git). |
| `.gitignore` | Tells git which files to leave out of version control. |
| `LICENSE` | The project's license. |
