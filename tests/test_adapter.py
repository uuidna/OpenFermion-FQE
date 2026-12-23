import unittest

from openfermion_fqe_qpu import hydrogen_ansatz, quantumlib_metadata, trotter_evolution


class OpenFermionFqeAdapterTests(unittest.TestCase):
    def test_metadata_names_upstream_package(self) -> None:
        meta = quantumlib_metadata()
        self.assertEqual(meta["repository"], "OpenFermion-FQE")
        self.assertEqual(meta["package"], "fqe")

    def test_hydrogen_ansatz_at_zero_is_hartree_fock(self) -> None:
        chem = hydrogen_ansatz(0.7414, 0.0)
        mol = chem["molecule"]
        self.assertAlmostEqual(mol["bondLength"], 0.7414, places=4)
        self.assertAlmostEqual(mol["hartreeFock"], -1.1167, places=3)
        self.assertAlmostEqual(mol["fci"], -1.1373, places=3)
        self.assertAlmostEqual(chem["energy"], mol["hartreeFock"], places=8)

    def test_hydrogen_ansatz_lowers_energy_toward_fci(self) -> None:
        chem = hydrogen_ansatz(0.7414, 0.1)
        self.assertLess(chem["energy"], chem["molecule"]["hartreeFock"])
        self.assertGreaterEqual(chem["energy"], chem["molecule"]["fci"] - 1e-9)
        self.assertAlmostEqual(chem["norm"], 1.0, places=10)

    def test_trotter_evolution_converges(self) -> None:
        trot = trotter_evolution(1.0)
        fidelities = [s["fidelity"] for s in trot["steps"]]
        self.assertEqual(fidelities, sorted(fidelities))
        self.assertGreater(trot["bestFidelity"], 0.99)
        self.assertTrue(trot["converges"])

    def test_rejects_bad_input(self) -> None:
        with self.assertRaises(ValueError):
            hydrogen_ansatz(-1.0)

    def test_no_network_client_remains(self) -> None:
        import importlib.util

        self.assertIsNone(importlib.util.find_spec("openfermion_fqe_qpu.mcp_client"))


if __name__ == "__main__":
    unittest.main()
