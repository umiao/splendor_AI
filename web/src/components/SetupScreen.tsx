import { useState } from 'react'

interface SetupScreenProps {
  onStartGame: (numPlayers: number, playerTypes: string[]) => void
  loading: boolean
  error: string | null
}

export function SetupScreen({ onStartGame, loading, error }: SetupScreenProps) {
  const [numPlayers, setNumPlayers] = useState(2)
  const [playerTypes, setPlayerTypes] = useState<string[]>(['human', 'greedy'])

  const handlePlayerTypeChange = (index: number, type: string) => {
    const newTypes = [...playerTypes]
    newTypes[index] = type
    setPlayerTypes(newTypes)
  }

  const handleNumPlayersChange = (num: number) => {
    setNumPlayers(num)
    const newTypes = Array(num).fill('human')
    newTypes[1] = 'greedy' // Default: player 2 is AI
    setPlayerTypes(newTypes)
  }

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    onStartGame(numPlayers, playerTypes)
  }

  return (
    <div className="setup-screen">
      <h1>💎 Splendor</h1>

      <div className="setup-form">
        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Number of Players</label>
            <select
              value={numPlayers}
              onChange={(e) => handleNumPlayersChange(Number(e.target.value))}
              disabled={loading}
            >
              <option value={2}>2 Players</option>
              <option value={3}>3 Players</option>
              <option value={4}>4 Players</option>
            </select>
          </div>

          <div className="form-group">
            <label>Player Types</label>
            <div className="player-types">
              {Array.from({ length: numPlayers }, (_, i) => (
                <div key={i} className="player-type-row">
                  <span>Player {i + 1}:</span>
                  <select
                    value={playerTypes[i]}
                    onChange={(e) => handlePlayerTypeChange(i, e.target.value)}
                    disabled={loading}
                  >
                    <option value="human">Human</option>
                    <option value="random">AI (Random)</option>
                    <option value="greedy">AI (Greedy)</option>
                  </select>
                </div>
              ))}
            </div>
          </div>

          <button
            type="submit"
            className="start-button"
            disabled={loading}
          >
            {loading ? 'Starting Game...' : 'Start Game'}
          </button>
        </form>
      </div>
    </div>
  )
}
