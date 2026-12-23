"""OpenFermion-FQE adapter: H2 ansatz and Trotter evolution computed locally with upstream FQE."""

from .adapter import REPOSITORY, hydrogen_ansatz, quantumlib_metadata, trotter_evolution

__all__ = ["REPOSITORY", "hydrogen_ansatz", "quantumlib_metadata", "trotter_evolution"]
