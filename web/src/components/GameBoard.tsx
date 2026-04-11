import { useState, useEffect } from 'react'
import { SplendorAPI } from '../api'
import { PlayerArea } from './PlayerArea'
import { CardTable } from './CardTable'
import { NobleDisplay } from './NobleDisplay'
import { TokenBank } from './TokenBank'
import { TokenSelector } from './TokenSelector'
import type { GameInfo, Action } from '../types'
import './GameBoard.css'

interface GameBoardProps {
  gameInfo: GameInfo
  onGameUpdate: (info: GameInfo) => void
  onNewGame: () => void
}

export function GameBoard({ gameInfo, onGameUpdate, onNewGame }: GameBoardProps) {
  const [legalActions, setLegalActions] = useState<Action[]>([])
  const [selectedAction, setSelectedAction] = useState<Action | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const { state, game_id, done, winner } = gameInfo

  // Load legal actions
  useEffect(() => {
    if (!done) {
      SplendorAPI.getLegalActions(game_id)
        .then(setLegalActions)
        .catch(err => console.error('Failed to load legal actions:', err))
    }
  }, [game_id, state.current_player, done])

  const handleExecuteAction = async (action: Action) => {
    setLoading(true)
    setError(null)

    try {
      const info = await SplendorAPI.executeAction(game_id, action)
      onGameUpdate(info)
      setSelectedAction(null)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to execute action')
    } finally {
      setLoading(false)
    }
  }

  const handleAIMove = async () => {
    setLoading(true)
    setError(null)

    try {
      const info = await SplendorAPI.aiMove(game_id)
      onGameUpdate(info)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to execute AI move')
    } finally {
      setLoading(false)
    }
  }

  const currentPlayer = state.players[state.current_player]

  return (
    <div className="game-board">
      <div className="game-header">
        <h1>Splendor</h1>
        <div className="game-info">
          <span>Round {state.round}</span>
          {state.final_round && <span className="final-round">FINAL ROUND</span>}
        </div>
        <button onClick={onNewGame} className="new-game-button">
          New Game
        </button>
      </div>

      {error && (
        <div className="error-message">{error}</div>
      )}

      {done && winner !== undefined && (
        <div className="game-over-message">
          <h2>Game Over!</h2>
          <p>Player {winner + 1} wins!</p>
          <div className="final-scores">
            {state.players.map(p => (
              <div key={p.id}>Player {p.id + 1}: {p.score} points</div>
            ))}
          </div>
        </div>
      )}

      <div className="board-layout">
        <div className="left-column">
          <TokenBank bank={state.bank} />
          <NobleDisplay nobles={state.nobles} />
        </div>

        <div className="center-column">
          <TokenSelector
            bank={state.bank}
            legalActions={legalActions}
            onSelectAction={handleExecuteAction}
            disabled={loading || done}
            currentPlayerGems={currentPlayer.gems}
          />

          <CardTable
            visibleCards={state.visible_cards}
            deckRemaining={state.deck_remaining}
            legalActions={legalActions}
            selectedAction={selectedAction}
            onSelectAction={setSelectedAction}
            disabled={loading || done}
          />

          <div className="actions-panel">
            <h3>Current Player: {state.current_player + 1}</h3>

            {selectedAction && (
              <div className="selected-action">
                <p>Selected: {formatAction(selectedAction)}</p>
                <button
                  onClick={() => handleExecuteAction(selectedAction)}
                  disabled={loading}
                  className="execute-button"
                >
                  Execute Action
                </button>
                <button
                  onClick={() => setSelectedAction(null)}
                  disabled={loading}
                >
                  Cancel
                </button>
              </div>
            )}

            <button
              onClick={handleAIMove}
              disabled={loading || done}
              className="ai-move-button"
            >
              AI Move
            </button>
          </div>
        </div>

        <div className="right-column">
          {state.players.map((player, idx) => (
            <PlayerArea
              key={player.id}
              player={player}
              isCurrentPlayer={idx === state.current_player}
            />
          ))}
        </div>
      </div>
    </div>
  )
}

function formatAction(action: Action): string {
  switch (action.type) {
    case 'take_tokens':
      const tokens = Object.entries(action.tokens || {})
        .map(([color, qty]) => `${qty} ${color}`)
        .join(', ')
      return `Take tokens: ${tokens}`
    case 'reserve':
      return `Reserve card from tier ${action.tier} ${action.position !== null ? `position ${action.position}` : 'deck'}`
    case 'buy':
      return action.reserved_index !== null
        ? `Buy reserved card ${action.reserved_index}`
        : `Buy card from tier ${action.tier} position ${action.position}`
    default:
      return 'Unknown action'
  }
}
