# OpenFermion-FQE · QPU Adapter

The Fermionic Quantum Emulator (FQE) is a fermionic simulation research tool specializing in quantum circuits.

- **Upstream model**: <https://github.com/quantumlib/OpenFermion-FQE>
- **Primary language**: Python
- **QPU endpoint**: <https://qpu.uuidna.com/api/mcp>
- **QPU tools**: `chemistry-simulation`, `algorithm`
- **QPU register address**: `a95cae1a-6fc8-3333-a5fd-09d6b45a9dd3`

## Test

```bash
npm run test:native   # PYTHONPATH=src python3 -m unittest discover -s tests -v
npm test              # node --test tests/adapter.test.ts
```

## Licence

CC-BY-NC-ND-4.0, the licence of the qpu service ([LICENSE](LICENSE)).

## QPU capacity

The QPU register's capacity, read live and multiplied out level by level (122 qubits in one UUID, 32 in a handle, 2^32 handles): see [QPU-CAPACITY.md](QPU-CAPACITY.md) and `node qpu-capacity.mjs`.
