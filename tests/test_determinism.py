"""Tests for determinism and reproducibility."""

import pytest
from engine.env.splendor_env import SplendorEnv
from engine.agents.random_agent import RandomAgent


class TestDeterminism:
    """Tests for deterministic behavior."""

    def test_same_seed_same_game(self):
        """Test that same seed produces identical games."""
        def play_game(seed):
            env = SplendorEnv(num_players=2)
            env.reset(seed=seed)

            agents = [RandomAgent(0, seed=seed), RandomAgent(1, seed=seed)]

            states = []
            for _ in range(10):  # Play 10 steps
                legal = env.legal_actions()
                if not legal:
                    break

                current_player = env.state.current_player
                action = agents[current_player].select_action(env, legal)

                obs, reward, done, info = env.step(action)
                states.append(env.get_state_hash())

                if done:
                    break

            return states

        # Play same game twice
        states1 = play_game(seed=12345)
        states2 = play_game(seed=12345)

        # Should be identical
        assert states1 == states2

    def test_different_seed_different_game(self):
        """Test that different seeds produce different games."""
        env1 = SplendorEnv(num_players=2)
        env1.reset(seed=1)

        env2 = SplendorEnv(num_players=2)
        env2.reset(seed=2)

        # Different initial states
        hash1 = env1.get_state_hash()
        hash2 = env2.get_state_hash()

        assert hash1 != hash2

    def test_copy_produces_identical_state(self):
        """Test that copying an environment produces identical state."""
        env = SplendorEnv(num_players=2)
        env.reset(seed=42)

        # Take a few steps
        for _ in range(5):
            legal = env.legal_actions()
            if legal:
                env.step(legal[0])

        # Copy
        env_copy = env.copy()

        # Should have same state
        assert env.get_state_hash() == env_copy.get_state_hash()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
