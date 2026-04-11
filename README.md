# Splendor AI Engine

A rules-complete, deterministic Splendor game engine with Gym-like interface for reinforcement learning research.

## Features

- **Complete Game Rules**: All Splendor mechanics including nobles, reservations, token limits, and endgame
- **Deterministic**: Seeded RNG for reproducible games
- **Gym-like Interface**: Standard RL environment API
- **AI Agents**: Random and Greedy baseline agents
- **Modular Design**: Object-oriented, extensible architecture

## Project Structure

```
splendor_AI/
├── engine/              # Core game engine
│   ├── entities/        # Game entities (Card, Noble, Player, etc.)
│   ├── core/           # Game state, actions, rules
│   ├── env/            # Gym-like environment
│   ├── agents/         # AI agents
│   └── utils/          # Utilities (RNG, hashing)
├── tests/              # Test suite
├── scripts/            # Asset processing scripts
└── media_asset/        # Source media files
```

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Install package in development mode
pip install -e .
```

## Quick Start

```python
from engine import SplendorEnv
from engine.agents import RandomAgent, GreedyAgent

# Create environment
env = SplendorEnv(num_players=2)
env.reset(seed=42)

# Create agents
agents = [RandomAgent(0), GreedyAgent(1)]

# Play game
done = False
while not done:
    # Render current state
    env.render()

    # Get legal actions
    legal_actions = env.legal_actions()

    # Agent selects action
    current_player = env.state.current_player
    action = agents[current_player].select_action(env, legal_actions)

    # Execute action
    obs, reward, done, info = env.step(action)

# Show final result
print(f"Winner: Player {info['winner']}")
print(f"Scores: {info['scores']}")
```

## Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=engine --cov-report=html

# Run specific test file
pytest tests/test_env.py -v
```

## Game Rules Summary

**Objective**: Be the first to reach 15 victory points

**Actions**:
1. **Take Tokens**: Take 3 different colored tokens OR 2 of the same color (if 4+ available)
2. **Reserve Card**: Reserve a card (from table or deck) and take 1 gold token
3. **Buy Card**: Purchase a card using gems (bonuses reduce cost)

**Nobles**: Automatically visit if you meet their requirements (earn 3 VP)

**Token Limit**: Max 10 tokens per player

**Endgame**: Game ends after all players take equal turns once someone reaches 15 VP

## API Reference

### SplendorEnv

```python
env = SplendorEnv(num_players=2)

# Reset environment
obs = env.reset(seed=42)

# Get legal actions
actions = env.legal_actions()

# Take step
obs, reward, done, info = env.step(action)

# Render
env.render(mode="human")

# Get state hash
hash = env.get_state_hash()
```

### Agents

```python
from engine.agents import RandomAgent, GreedyAgent

# Random agent (uniform over legal moves)
agent = RandomAgent(player_id=0, seed=42)

# Greedy agent (maximizes immediate VP)
agent = GreedyAgent(player_id=1)

# Select action
action = agent.select_action(env, legal_actions)
```

## Development

### Adding New Agents

Extend `BaseAgent` and implement `select_action`:

```python
from engine.agents import BaseAgent

class MyAgent(BaseAgent):
    def select_action(self, env, legal_actions):
        # Your strategy here
        return legal_actions[0]
```

### Modifying Game Rules

Edit `engine/core/rules.py` to change legal move generation or action application.

## Web Prototype

A fully playable browser-based game is available! See `WEB_README.md` for details.

**Quick Start:**
```bash
# Terminal 1: Start API
python api/app.py

# Terminal 2: Start Web App
cd web
npm install
npm run dev

# Open browser: http://localhost:3000
```

## Roadmap

- [x] Core engine with complete rules
- [x] Gym-like environment interface
- [x] Random and Greedy agents
- [x] Unit tests and determinism tests
- [x] Asset pipeline for card/noble images
- [x] Web prototype (React + TypeScript)
- [x] Flask API backend
- [ ] Advanced RL agents (DQN, PPO, etc.)

## License

Internal research project

## Contributing

This is a research project. For questions or contributions, contact the team.
