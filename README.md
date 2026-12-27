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

## Donate or partner

Donations, and partnerships that apply for grants together with us, go through psg.bg: [psg.bg/grants](https://psg.bg/grants) holds the partnership application. The author can also be supported directly through the links in [.github/FUNDING.yml](.github/FUNDING.yml).
