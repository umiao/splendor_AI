"""Flask API server for Splendor game."""

from flask import Flask, jsonify, request
from flask_cors import CORS
import uuid
from typing import Dict
import json

from engine import SplendorEnv
from engine.core.action import TakeTokensAction, ReserveAction, BuyAction, ActionType
from engine.entities.card import GemColor
from engine.agents import RandomAgent, GreedyAgent

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Custom JSON encoder to handle any serialization issues
class CustomJSONEncoder(json.JSONEncoder):
    def default(self, obj):
        try:
            return super().default(obj)
        except TypeError:
            return str(obj)

app.json_encoder = CustomJSONEncoder

# Store active games in memory
# In production, use Redis or database
games: Dict[str, SplendorEnv] = {}
game_agents: Dict[str, list] = {}


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok", "message": "Splendor API is running"})


@app.route('/api/game/new', methods=['POST'])
def create_game():
    """
    Create a new game.

    Body:
        {
            "num_players": 2,
            "seed": 42,
            "player_types": ["human", "greedy"]  # human, random, greedy
        }
    """
    try:
        data = request.json or {}
        num_players = data.get('num_players', 2)
        seed = data.get('seed', None)
        player_types = data.get('player_types', ['human', 'human'])

        print(f"[DEBUG] Creating game: num_players={num_players}, seed={seed}, types={player_types}")

        # Create game
        game_id = str(uuid.uuid4())
        env = SplendorEnv(num_players=num_players)
        env.reset(seed=seed)

        print(f"[DEBUG] Game {game_id} created and reset")

        games[game_id] = env

        # Create agents
        agents = []
        for i, player_type in enumerate(player_types):
            if player_type == 'random':
                agents.append(RandomAgent(i, seed=seed))
            elif player_type == 'greedy':
                agents.append(GreedyAgent(i))
            else:
                agents.append(None)  # Human player

        game_agents[game_id] = agents

        print(f"[DEBUG] Agents created: {[type(a).__name__ if a else 'Human' for a in agents]}")

        # Get initial state
        state = serialize_game_state(env)

        print(f"[DEBUG] State serialized successfully")

        return jsonify({
            "game_id": game_id,
            "state": state,
            "message": "Game created successfully"
        })

    except Exception as e:
        print(f"[ERROR] Failed to create game: {e}")
        import traceback
        traceback.print_exc()

        # Make absolutely sure we return valid JSON
        error_response = {
            "error": str(e),
            "type": type(e).__name__,
            "message": "Failed to create game"
        }
        return jsonify(error_response), 500


@app.route('/api/game/<game_id>', methods=['GET'])
def get_game(game_id):
    """Get current game state."""
    if game_id not in games:
        return jsonify({"error": "Game not found"}), 404

    env = games[game_id]
    state = serialize_game_state(env)

    return jsonify({"game_id": game_id, "state": state})


@app.route('/api/game/<game_id>/legal-actions', methods=['GET'])
def get_legal_actions(game_id):
    """Get legal actions for current player."""
    if game_id not in games:
        return jsonify({"error": "Game not found"}), 404

    env = games[game_id]
    legal_actions = env.legal_actions()

    serialized_actions = [serialize_action(action) for action in legal_actions]

    return jsonify({
        "game_id": game_id,
        "current_player": env.state.current_player,
        "legal_actions": serialized_actions
    })


@app.route('/api/game/<game_id>/action', methods=['POST'])
def execute_action(game_id):
    """
    Execute an action.

    Body:
        {
            "action": {
                "type": "take_tokens",
                "action_id": 0,
                "tokens": {"white": 1, "blue": 1, "green": 1}
            }
        }
    """
    if game_id not in games:
        return jsonify({"error": "Game not found"}), 404

    env = games[game_id]
    data = request.json
    action_data = data.get('action')

    # Deserialize action
    try:
        action = deserialize_action(action_data)
    except Exception as e:
        return jsonify({"error": f"Invalid action: {str(e)}"}), 400

    # Execute action
    try:
        obs, reward, done, info = env.step(action)
    except Exception as e:
        return jsonify({"error": f"Failed to execute action: {str(e)}"}), 400

    # Get updated state
    state = serialize_game_state(env)

    result = {
        "game_id": game_id,
        "state": state,
        "done": done,
        "info": info
    }

    if done:
        result["winner"] = info.get("winner")
        result["scores"] = info.get("scores")

    return jsonify(result)


@app.route('/api/game/<game_id>/ai-move', methods=['POST'])
def ai_move(game_id):
    """Let AI make a move for current player."""
    if game_id not in games:
        return jsonify({"error": "Game not found"}), 404

    env = games[game_id]
    agents = game_agents.get(game_id, [])

    current_player = env.state.current_player

    if current_player >= len(agents) or agents[current_player] is None:
        return jsonify({"error": "Current player is not an AI"}), 400

    agent = agents[current_player]

    # Get legal actions
    legal_actions = env.legal_actions()
    if not legal_actions:
        return jsonify({"error": "No legal actions available"}), 400

    # Agent selects action
    action = agent.select_action(env, legal_actions)

    # Execute action
    obs, reward, done, info = env.step(action)

    # Get updated state
    state = serialize_game_state(env)

    result = {
        "game_id": game_id,
        "state": state,
        "action": serialize_action(action),
        "done": done,
        "info": info
    }

    if done:
        result["winner"] = info.get("winner")
        result["scores"] = info.get("scores")

    return jsonify(result)


@app.route('/api/game/<game_id>/delete', methods=['DELETE'])
def delete_game(game_id):
    """Delete a game."""
    if game_id in games:
        del games[game_id]
        if game_id in game_agents:
            del game_agents[game_id]
        return jsonify({"message": "Game deleted successfully"})
    return jsonify({"error": "Game not found"}), 404


def serialize_game_state(env: SplendorEnv) -> dict:
    """Serialize game state to JSON."""
    try:
        state = env.state

        return {
            "current_player": int(state.current_player),
            "round": int(state.round_number),
            "final_round": bool(state.final_round),
            "bank": {color.value: int(qty) for color, qty in state.bank.tokens.items()},
            "visible_cards": {
                str(tier): [
                    serialize_card(card) if card else None
                    for card in cards
                ]
                for tier, cards in state.visible_cards.items()
            },
            "nobles": [serialize_noble(noble) for noble in state.nobles],
            "deck_remaining": {
                str(tier): int(deck.remaining())
                for tier, deck in state.decks.items()
            },
            "players": [serialize_player(player) for player in state.players]
        }
    except Exception as e:
        print(f"[ERROR] Failed to serialize game state: {e}")
        import traceback
        traceback.print_exc()
        raise


def serialize_card(card) -> dict:
    """Serialize a card."""
    return {
        "id": str(card.card_id),
        "tier": int(card.tier),
        "points": int(card.points),
        "bonus": str(card.bonus.value),
        "cost": {str(color.value): int(qty) for color, qty in card.cost.items()}
    }


def serialize_noble(noble) -> dict:
    """Serialize a noble."""
    return {
        "id": str(noble.noble_id),
        "points": int(noble.points),
        "requirements": {str(color.value): int(qty) for color, qty in noble.requirements.items()}
    }


def serialize_player(player) -> dict:
    """Serialize a player."""
    return {
        "id": int(player.player_id),
        "score": int(player.score),
        "gems": {str(color.value): int(qty) for color, qty in player.gems.items()},
        "cards": [serialize_card(card) for card in player.cards],
        "reserved": [serialize_card(card) for card in player.reserved],
        "nobles": [serialize_noble(noble) for noble in player.nobles],
        "bonuses": {str(color.value): int(qty) for color, qty in player.card_bonuses.items()}
    }


def serialize_action(action) -> dict:
    """Serialize an action."""
    result = {
        "type": action.action_type.value,
        "action_id": action.action_id
    }

    if isinstance(action, TakeTokensAction):
        result["tokens"] = {color.value: qty for color, qty in action.tokens.items()}

    elif isinstance(action, ReserveAction):
        result["tier"] = action.tier
        result["position"] = action.position

    elif isinstance(action, BuyAction):
        result["tier"] = action.tier
        result["position"] = action.position
        result["reserved_index"] = action.reserved_index

    return result


def deserialize_action(data: dict):
    """Deserialize an action from JSON."""
    action_type = ActionType(data["type"])
    action_id = data["action_id"]

    if action_type == ActionType.TAKE_TOKENS:
        tokens = {
            GemColor(color): qty
            for color, qty in data["tokens"].items()
        }
        return TakeTokensAction(
            action_type=action_type,
            action_id=action_id,
            tokens=tokens
        )

    elif action_type == ActionType.RESERVE:
        return ReserveAction(
            action_type=action_type,
            action_id=action_id,
            tier=data["tier"],
            position=data.get("position")
        )

    elif action_type == ActionType.BUY:
        return BuyAction(
            action_type=action_type,
            action_id=action_id,
            tier=data.get("tier"),
            position=data.get("position"),
            reserved_index=data.get("reserved_index")
        )

    else:
        raise ValueError(f"Unknown action type: {action_type}")


if __name__ == '__main__':
    print("=" * 60)
    print("SPLENDOR API SERVER")
    print("=" * 60)
    print("\nStarting Flask development server...")
    print("API will be available at: http://localhost:5000")
    print("\nEndpoints:")
    print("  GET  /api/health")
    print("  POST /api/game/new")
    print("  GET  /api/game/<id>")
    print("  GET  /api/game/<id>/legal-actions")
    print("  POST /api/game/<id>/action")
    print("  POST /api/game/<id>/ai-move")
    print("  DELETE /api/game/<id>/delete")
    print("\n" + "=" * 60)

    app.run(debug=True, port=5000)
