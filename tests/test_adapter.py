import unittest
from openfermion_fqe_qpu import hydrogen_ansatz, quantumlib_metadata, trotter_evolution


class OpenFermionFqeAdapterTests(unittest.TestCase):
    def test_fqe_and_trotter(self) -> None:
        repo = quantumlib_metadata()["structuredContent"]["repositories"][0]
        self.assertEqual(repo["name"], "OpenFermion-FQE")
        self.assertTrue(repo["sealed"])
        chem = hydrogen_ansatz()["structuredContent"]
        self.assertIn("molecule", chem)
        trot = trotter_evolution(1.0)["structuredContent"]
        self.assertTrue(trot["converges"])
        self.assertGreater(trot["bestFidelity"], 0.99)


if __name__ == "__main__":
    unittest.main()
