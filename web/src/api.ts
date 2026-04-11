/**
 * API client for Splendor backend.
 */

import type { GameInfo, Action } from './types';

// Direct connection to API server (port 5000)
// Browser at localhost:3000 connects directly to API at localhost:5000
// CORS is enabled on the API server so this works fine
const API_BASE = 'http://localhost:5000/api';

export class SplendorAPI {
  /**
   * Create a new game.
   */
  static async createGame(
    numPlayers: number = 2,
    seed?: number,
    playerTypes: string[] = ['human', 'greedy']
  ): Promise<GameInfo> {
    const response = await fetch(`${API_BASE}/game/new`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        num_players: numPlayers,
        seed,
        player_types: playerTypes
      })
    });

    if (!response.ok) {
      throw new Error(`Failed to create game: ${response.statusText}`);
    }

    return response.json();
  }

  /**
   * Get current game state.
   */
  static async getGame(gameId: string): Promise<GameInfo> {
    const response = await fetch(`${API_BASE}/game/${gameId}`);

    if (!response.ok) {
      throw new Error(`Failed to get game: ${response.statusText}`);
    }

    return response.json();
  }

  /**
   * Get legal actions for current player.
   */
  static async getLegalActions(gameId: string): Promise<Action[]> {
    const response = await fetch(`${API_BASE}/game/${gameId}/legal-actions`);

    if (!response.ok) {
      throw new Error(`Failed to get legal actions: ${response.statusText}`);
    }

    const data = await response.json();
    return data.legal_actions;
  }

  /**
   * Execute an action.
   */
  static async executeAction(gameId: string, action: Action): Promise<GameInfo> {
    const response = await fetch(`${API_BASE}/game/${gameId}/action`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ action })
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.error || `Failed to execute action: ${response.statusText}`);
    }

    return response.json();
  }

  /**
   * Let AI make a move.
   */
  static async aiMove(gameId: string): Promise<GameInfo> {
    const response = await fetch(`${API_BASE}/game/${gameId}/ai-move`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' }
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.error || `Failed to execute AI move: ${response.statusText}`);
    }

    return response.json();
  }

  /**
   * Delete a game.
   */
  static async deleteGame(gameId: string): Promise<void> {
    const response = await fetch(`${API_BASE}/game/${gameId}/delete`, {
      method: 'DELETE'
    });

    if (!response.ok) {
      throw new Error(`Failed to delete game: ${response.statusText}`);
    }
  }
}
