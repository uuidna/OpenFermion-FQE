import test from "node:test";
import assert from "node:assert/strict";
import { hydrogenAnsatz, quantumlibMetadata, REPOSITORY, trotterEvolution } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter computes locally through upstream FQE`, () => {
  assert.equal(quantumlibMetadata().package, "fqe");
  const trot = trotterEvolution(1);
  assert.equal(trot.converges, true);
  assert.ok(trot.bestFidelity > 0.99);
  const chem = hydrogenAnsatz(0.7414, 0);
  assert.equal(chem.molecule.bondLength, 0.7414);
  assert.ok(Math.abs(chem.molecule.hartreeFock - -1.1167) < 1e-3);
  assert.ok(Math.abs(chem.molecule.fci - -1.1373) < 1e-3);
  assert.throws(() => hydrogenAnsatz(-1), /positive/);
});
