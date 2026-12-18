import unittest
from openfermion_fqe_qpu.mcp_client import call_tool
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


    def test_full_use_cases(self) -> None:
        from openfermion_fqe_qpu.mcp_client import assert_proof_receipt, list_tools
        self.assertTrue({"chemistry-simulation", "algorithm"}.issubset({t["name"] for t in list_tools()}))
        assert_proof_receipt(call_tool("algorithm", {"name": "vqe", "steps": 20}))
        with self.assertRaises(RuntimeError):
            call_tool("chemistry-simulation", {"bond_length": -1})


if __name__ == "__main__":
    unittest.main()
