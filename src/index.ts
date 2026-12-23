import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

export const REPOSITORY = "OpenFermion-FQE";

const SRC = fileURLToPath(new URL(".", import.meta.url));

export interface Molecule {
  geometry: Array<[string, [number, number, number]]>;
  bondLength: number;
  basis: string;
  nuclearRepulsion: number;
  hartreeFock: number;
  fci: number;
}

export interface AnsatzResult {
  repository: string;
  molecule: Molecule;
  theta: number;
  energy: number;
  norm: number;
  fqe: string;
}

export interface TrotterResult {
  repository: string;
  name: "trotter";
  molecule: Molecule;
  theta: number;
  steps: Array<{ trotterSteps: number; fidelity: number }>;
  bestFidelity: number;
  converges: boolean;
  fqe: string;
}

export interface QuantumlibMetadata {
  repository: string;
  upstream: string;
  package: string;
  version: string;
  functions: string[];
}

function runPython<T>(args: string[]): T {
  const python = process.env.PYTHON ?? "python3";
  const run = spawnSync(python, ["-m", "openfermion_fqe_qpu", ...args], {
    encoding: "utf8",
    env: { ...process.env, PYTHONPATH: [SRC, process.env.PYTHONPATH].filter(Boolean).join(":") },
  });
  if (run.error) throw run.error;
  const out = JSON.parse(run.stdout || "{}");
  if (run.status !== 0) throw new Error(out.error ?? run.stderr);
  return out as T;
}

export function quantumlibMetadata(): QuantumlibMetadata {
  return runPython<QuantumlibMetadata>(["metadata"]);
}

export function hydrogenAnsatz(bondLength = 0.7414, theta = 0.1): AnsatzResult {
  return runPython<AnsatzResult>(["hydrogen_ansatz", String(bondLength), String(theta)]);
}

export function trotterEvolution(theta = 1): TrotterResult {
  return runPython<TrotterResult>(["trotter_evolution", String(theta)]);
}
