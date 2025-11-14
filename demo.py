"""Demo script showing how to use the Splendor engine."""

from engine import SplendorEnv
from engine.agents import RandomAgent, GreedyAgent


def play_game(num_players=2, seed=42, max_steps=1000, render=True):
    """
    Play a complete game of Splendor.

    Args:
        num_players: Number of players (2-4)
        seed: Random seed
        max_steps: Maximum steps before timeout
        render: Whether to render game state

    Returns:
        Dictionary with game results
    """
    # Create environment
    env = SplendorEnv(num_players=num_players)
    env.reset(seed=seed)

    # Create agents (Player 0: Greedy, others: Random)
    agents = [GreedyAgent(0)]
    for i in range(1, num_players):
        agents.append(RandomAgent(i, seed=seed + i))

    print(f"=== Starting Splendor Game ===")
    print(f"Players: {num_players}")
    print(f"Seed: {seed}")
    print(f"Agents: {[type(a).__name__ for a in agents]}")
    print()

    # Play game
    step = 0
    done = False

    while step < max_steps and not done:
        # Get current state
        current_player = env.state.current_player

        if render and step % 10 == 0:  # Render every 10 steps
            print(f"\n--- Step {step} ---")
            env.render()

        # Get legal actions
        legal_actions = env.legal_actions()
        if not legal_actions:
            print("No legal actions available!")
            break

        # Agent selects action
        action = agents[current_player].select_action(env, legal_actions)

        if render:
            print(f"Player {current_player} ({type(agents[current_player]).__name__}): {action}")

        # Execute action
        obs, reward, done, info = env.step(action)

        step += 1

    # Final results
    print("\n" + "=" * 60)
    print("GAME OVER!")
    print("=" * 60)

    if done:
        env.render()
        print(f"\nWinner: Player {info['winner']}")
        print(f"Final Scores: {info['scores']}")
        print(f"Total Rounds: {info['round']}")
        print(f"Total Steps: {step}")

        return {
            "winner": info["winner"],
            "scores": info["scores"],
            "rounds": info["round"],
            "steps": step,
            "completed": True,
        }
    else:
        print(f"Game timed out after {step} steps")
        return {
            "completed": False,
            "steps": step,
        }


def test_determinism():
    """Test that games are deterministic."""
    print("\n=== Testing Determinism ===\n")

    def get_final_hash(seed):
        env = SplendorEnv(num_players=2)
        env.reset(seed=seed)
        agents = [RandomAgent(0, seed=seed), RandomAgent(1, seed=seed)]

        for _ in range(20):  # Play 20 steps
            legal = env.legal_actions()
            if not legal:
                break
            current = env.state.current_player
            action = agents[current].select_action(env, legal)
            obs, reward, done, info = env.step(action)
            if done:
                break

        return env.get_state_hash()

    # Same seed should give same result
    hash1 = get_final_hash(seed=999)
    hash2 = get_final_hash(seed=999)

    if hash1 == hash2:
        print("✓ Determinism test PASSED")
        print(f"  Same seed (999) produced identical states")
    else:
        print("✗ Determinism test FAILED")
        print(f"  Hash 1: {hash1[:16]}...")
        print(f"  Hash 2: {hash2[:16]}...")


def run_multiple_games(num_games=5):
    """Run multiple games and collect statistics."""
    print("\n=== Running Multiple Games ===\n")

    results = []
    for i in range(num_games):
        print(f"\nGame {i+1}/{num_games}")
        print("-" * 40)
        result = play_game(num_players=2, seed=i, render=False)
        results.append(result)

    # Statistics
    print("\n=== Statistics ===")
    completed = [r for r in results if r["completed"]]
    print(f"Completed games: {len(completed)}/{num_games}")

    if completed:
        avg_steps = sum(r["steps"] for r in completed) / len(completed)
        avg_rounds = sum(r["rounds"] for r in completed) / len(completed)

        print(f"Average steps: {avg_steps:.1f}")
        print(f"Average rounds: {avg_rounds:.1f}")

        # Count wins
        wins = {}
        for r in completed:
            winner = r["winner"]
            wins[winner] = wins.get(winner, 0) + 1

        print(f"Win distribution: {wins}")


if __name__ == "__main__":
    # Play a single game with rendering
    print("=" * 60)
    print("SPLENDOR ENGINE DEMO")
    print("=" * 60)

    play_game(num_players=2, seed=42, render=True)

    # Test determinism
    test_determinism()

    # Run multiple games
    run_multiple_games(num_games=5)

    print("\n" + "=" * 60)
    print("Demo complete!")
    print("=" * 60)
