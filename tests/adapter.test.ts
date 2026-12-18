import test from "node:test";
import assert from "node:assert/strict";
import { assertProofReceipt, callQpuTool, callQpuToolExpectError, getQuantumlibEntry, listQpuTools, REPOSITORY, runModelProbe } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter connects cleanly and tests all mapped tools`, async () => {
  const { tools } = await listQpuTools();
  for (const reqTool of ["chemistry-simulation", "algorithm"]) assert.ok(tools.some((t) => t.name === reqTool));
  const meta = await getQuantumlibEntry();
  assert.equal(meta.structuredContent.repositories[0].sealed, true);
  assertProofReceipt(meta);

  const probe = await runModelProbe();
  assertProofReceipt(probe);
  assert.equal(probe.structuredContent.converges, true);

  const vqe = await callQpuTool("algorithm", { name: "vqe", steps: 20 });
  assertProofReceipt(vqe);
  const chem = await callQpuTool("chemistry-simulation", { bond_length: 0.7414 });
  assertProofReceipt(chem);
  assert.equal((chem.structuredContent.molecule as { bondLength: number }).bondLength, 0.7414);

  await callQpuToolExpectError("chemistry-simulation", { bond_length: -1 });
});
