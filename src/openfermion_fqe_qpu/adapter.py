"""H2 ansatz energies and Trotter evolution computed locally with the upstream fqe package."""

from __future__ import annotations

import tempfile
from importlib.metadata import version
from typing import Any

REPOSITORY = "OpenFermion-FQE"
UPSTREAM = "https://github.com/quantumlib/OpenFermion-FQE"
TROTTER_STEPS = (1, 2, 4, 8, 16)


def _h2(bond_length: float) -> tuple[Any, Any, float]:
    """PySCF H2/STO-3G (via openfermionpyscf): molecule, normal-ordered FermionOperator without constant, constant."""
    from openfermion import MolecularData, get_fermion_operator, normal_ordered
    from openfermionpyscf import run_pyscf

    if not bond_length > 0:
        raise ValueError(f"bond_length must be positive, got {bond_length}")
    with tempfile.TemporaryDirectory() as data_directory:
        molecule = MolecularData([("H", (0, 0, 0)), ("H", (0, 0, bond_length))], "sto-3g", 1, 0, data_directory=data_directory)
        molecule = run_pyscf(molecule, run_scf=True, run_fci=True)
    operator = normal_ordered(get_fermion_operator(molecule.get_molecular_hamiltonian()))
    constant = float(operator.terms.pop((), 0.0).real)
    return molecule, operator, constant


def _molecule(molecule: Any, bond_length: float) -> dict[str, Any]:
    return {
        "geometry": molecule.geometry,
        "bondLength": bond_length,
        "basis": molecule.basis,
        "nuclearRepulsion": float(molecule.nuclear_repulsion),
        "hartreeFock": float(molecule.hf_energy),
        "fci": float(molecule.fci_energy),
    }


def _hartree_fock(molecule: Any) -> Any:
    import fqe

    wfn = fqe.get_wavefunction(molecule.n_electrons, molecule.multiplicity - 1, molecule.n_orbitals)
    wfn.set_wfn(strategy="hartree-fock")
    return wfn


def hydrogen_ansatz(bond_length: float = 0.7414, theta: float = 0.1) -> dict[str, Any]:
    """Energy of exp(theta (a3^ a2^ a1 a0 - h.c.)) applied to the H2 Hartree-Fock state, evolved in FQE."""
    import fqe
    from openfermion import FermionOperator, hermitian_conjugated

    molecule, operator, constant = _h2(bond_length)
    norb = molecule.n_orbitals
    hamiltonian = fqe.get_hamiltonian_from_openfermion(operator, norb=norb)
    double = FermionOperator("3^ 2^ 1 0")
    generator = fqe.get_hamiltonian_from_openfermion(1j * (double - hermitian_conjugated(double)), norb=norb)
    wfn = _hartree_fock(molecule).time_evolve(theta, generator)
    return {
        "repository": REPOSITORY,
        "molecule": _molecule(molecule, bond_length),
        "theta": theta,
        "energy": float(wfn.expectationValue(hamiltonian).real) + constant,
        "norm": float(wfn.norm()),
        "fqe": version("fqe"),
    }


def trotter_evolution(theta: float = 1.0) -> dict[str, Any]:
    """First-order Trotter (one-body, two-body split) of exp(-i theta H) for H2/STO-3G at 0.7414 A from Hartree-Fock, against FQE's full evolution."""
    import fqe
    from openfermion import FermionOperator

    bond_length = 0.7414
    molecule, operator, _ = _h2(bond_length)
    norb = molecule.n_orbitals
    one_body, two_body = FermionOperator(), FermionOperator()
    for term, coefficient in operator.terms.items():
        (one_body if len(term) == 2 else two_body).terms[term] = coefficient
    full = fqe.get_hamiltonian_from_openfermion(operator, norb=norb)
    h1 = fqe.get_hamiltonian_from_openfermion(one_body, norb=norb)
    h2 = fqe.get_hamiltonian_from_openfermion(two_body, norb=norb)
    start = _hartree_fock(molecule)
    exact = start.time_evolve(theta, full)
    steps = []
    for n in TROTTER_STEPS:
        wfn = start
        for _ in range(n):
            wfn = wfn.time_evolve(theta / n, h1).time_evolve(theta / n, h2)
        steps.append({"trotterSteps": n, "fidelity": float(abs(fqe.vdot(exact, wfn)) ** 2)})
    fidelities = [s["fidelity"] for s in steps]
    best = max(fidelities)
    return {
        "repository": REPOSITORY,
        "name": "trotter",
        "molecule": _molecule(molecule, bond_length),
        "theta": theta,
        "steps": steps,
        "bestFidelity": best,
        "converges": fidelities == sorted(fidelities) and best > 0.99,
        "fqe": version("fqe"),
    }


def quantumlib_metadata() -> dict[str, Any]:
    return {
        "repository": REPOSITORY,
        "upstream": UPSTREAM,
        "package": "fqe",
        "version": version("fqe"),
        "functions": ["hydrogen_ansatz", "trotter_evolution"],
    }
