"""State hashing utilities for transposition tables."""

import hashlib
from typing import Any, Dict, List
import json


def state_hash(state_dict: Dict[str, Any]) -> str:
    """
    Generate a deterministic hash of a game state.

    Args:
        state_dict: Dictionary representation of game state

    Returns:
        Hexadecimal hash string
    """
    # Convert to JSON with sorted keys for deterministic ordering
    state_json = json.dumps(state_dict, sort_keys=True, default=str)
    return hashlib.sha256(state_json.encode()).hexdigest()


def quick_hash(*args: Any) -> int:
    """
    Generate a quick hash for basic comparisons.

    Args:
        *args: Values to hash

    Returns:
        Integer hash value
    """
    return hash(tuple(str(arg) for arg in args))
