/**
 * Type definitions for Splendor game.
 */

export type GemColor = 'white' | 'blue' | 'green' | 'red' | 'black' | 'gold';

export interface Card {
  id: string;
  tier: number;
  points: number;
  bonus: GemColor;
  cost: Partial<Record<GemColor, number>>;
}

export interface Noble {
  id: string;
  points: number;
  requirements: Partial<Record<GemColor, number>>;
}

export interface Player {
  id: number;
  score: number;
  gems: Partial<Record<GemColor, number>>;
  cards: Card[];
  reserved: Card[];
  nobles: Noble[];
  bonuses: Partial<Record<GemColor, number>>;
}

export interface GameState {
  current_player: number;
  round: number;
  final_round: boolean;
  bank: Partial<Record<GemColor, number>>;
  visible_cards: {
    [tier: string]: (Card | null)[];
  };
  nobles: Noble[];
  deck_remaining: {
    [tier: string]: number;
  };
  players: Player[];
}

export interface Action {
  type: 'take_tokens' | 'reserve' | 'buy';
  action_id: number;
  tokens?: Partial<Record<GemColor, number>>;
  tier?: number;
  position?: number | null;
  reserved_index?: number | null;
}

export interface GameInfo {
  game_id: string;
  state: GameState;
  done?: boolean;
  winner?: number;
  scores?: number[];
  info?: any;
}
