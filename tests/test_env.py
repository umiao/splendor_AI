"""Tests for Splendor environment."""

import pytest
from engine.env.splendor_env import SplendorEnv
from engine.agents.random_agent import RandomAgent


class TestSplendorEnv:
    """Tests for SplendorEnv."""

    def test_env_creation(self):
        """Test environment creation."""
        env = SplendorEnv(num_players=2)
        assert env.num_players == 2

    def test_reset(self):
        """Test environment reset."""
        env = SplendorEnv(num_players=2)
        obs = env.reset(seed=42)

        assert env.state is not None
        assert env.state.current_player == 0
        assert len(env.state.nobles) == 3  # 2 players + 1
        assert obs is not None

    def test_determinism(self):
        """Test that same seed produces same game."""
        env1 = SplendorEnv(num_players=2)
        obs1 = env1.reset(seed=42)

        env2 = SplendorEnv(num_players=2)
        obs2 = env2.reset(seed=42)

        # Same initial state
        assert env1.get_state_hash() == env2.get_state_hash()

    def test_legal_actions(self):
        """Test legal action generation."""
        env = SplendorEnv(num_players=2)
        env.reset(seed=42)

        legal = env.legal_actions()
        assert len(legal) > 0

    def test_step(self):
        """Test taking a step."""
        env = SplendorEnv(num_players=2)
        env.reset(seed=42)

        legal = env.legal_actions()
        action = legal[0]

        obs, reward, done, info = env.step(action)

        assert obs is not None
        assert isinstance(done, bool)
        assert isinstance(reward, float)

    def test_game_completion(self):
        """Test that a random game can complete."""
        env = SplendorEnv(num_players=2)
        env.reset(seed=42)

        agents = [RandomAgent(0, seed=42), RandomAgent(1, seed=43)]

        max_steps = 1000
        step = 0

        while step < max_steps:
            legal = env.legal_actions()
            if not legal:
                break

            current_player = env.state.current_player
            action = agents[current_player].select_action(env, legal)

            obs, reward, done, info = env.step(action)

            if done:
                assert info["winner"] is not None
                break

            step += 1

        assert step < max_steps, "Game did not complete in reasonable time"

    def test_render(self):
        """Test rendering."""
        env = SplendorEnv(num_players=2)
        env.reset(seed=42)

        output = env.render(mode="ansi")
        assert output is not None
        assert "Splendor" in output


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
