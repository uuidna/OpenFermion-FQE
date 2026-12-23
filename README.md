# OpenFermion-FQE · QPU Adapter

The Fermionic Quantum Emulator (FQE) is a fermionic simulation research tool specializing in quantum circuits.

- **Upstream model**: <https://github.com/quantumlib/OpenFermion-FQE>
- **Primary language**: Python
- **Computed by**: the upstream `fqe` package, locally, on an H2 STO-3G Hamiltonian from `openfermionpyscf`/PySCF (`hydrogen_ansatz`: UCC-double ansatz energy; `trotter_evolution`: first-order Trotter fidelity against full evolution); no network call

## Test

```bash
npm run test:native   # PYTHONPATH=src ${PYTHON:-python3} -m unittest discover -s tests -v (Python ≥ 3.10 with fqe installed)
npm test              # node --test tests/adapter.test.ts
```
