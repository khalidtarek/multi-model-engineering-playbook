"""Vendor-neutral delegation routing and evaluation reference implementation."""

from .core import (
    ContractError,
    ModelCatalog,
    RoutingEngine,
    StateStore,
    validate_contract,
)

__all__ = [
    "ContractError",
    "ModelCatalog",
    "RoutingEngine",
    "StateStore",
    "validate_contract",
]

__version__ = "2.0.0"
