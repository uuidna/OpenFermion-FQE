"""OpenFermion-FQE adapter backed by https://qpu.uuidna.com/api/mcp."""

from __future__ import annotations

from typing import Any
from .mcp_client import call_tool

REPOSITORY = "OpenFermion-FQE"


def quantumlib_metadata(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("quantumlib", {"repository": REPOSITORY, "documentation": True}, endpoint=endpoint)


def hydrogen_ansatz(bond_length: float = 0.7414, theta: float = 0.1, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("chemistry-simulation", {"bond_length": bond_length, "theta": theta}, endpoint=endpoint)


def trotter_evolution(theta: float = 1.0, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "trotter", "theta": theta}, endpoint=endpoint)
