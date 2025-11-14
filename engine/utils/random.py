"""Deterministic random number generator wrapper."""

import random
from typing import List, TypeVar

T = TypeVar('T')


class SeededRandom:
    """
    Wrapper around Python's random module for deterministic behavior.

    Ensures reproducibility by using a seeded random state.
    """

    def __init__(self, seed: int = 0):
        """
        Initialize with a seed.

        Args:
            seed: Random seed for reproducibility
        """
        self.seed = seed
        self._rng = random.Random(seed)

    def randint(self, a: int, b: int) -> int:
        """Generate random integer in [a, b]."""
        return self._rng.randint(a, b)

    def choice(self, seq: List[T]) -> T:
        """Choose random element from sequence."""
        return self._rng.choice(seq)

    def shuffle(self, seq: List[T]) -> None:
        """Shuffle sequence in-place."""
        self._rng.shuffle(seq)

    def sample(self, population: List[T], k: int) -> List[T]:
        """Sample k elements without replacement."""
        return self._rng.sample(population, k)

    def random(self) -> float:
        """Generate random float in [0.0, 1.0)."""
        return self._rng.random()

    def get_state(self):
        """Get the internal state of the RNG."""
        return self._rng.getstate()

    def set_state(self, state):
        """Set the internal state of the RNG."""
        self._rng.setstate(state)

    def copy(self) -> "SeededRandom":
        """Create a copy of this RNG with the same state."""
        new_rng = SeededRandom(self.seed)
        new_rng.set_state(self.get_state())
        return new_rng
