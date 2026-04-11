import { useState, useEffect } from 'react'
import { SplendorAPI } from './api'
import { GameBoard } from './components/GameBoard'
import { SetupScreen } from './components/SetupScreen'
import type { GameInfo } from './types'
import './App.css'

function App() {
  const [gameInfo, setGameInfo] = useState<GameInfo | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleStartGame = async (numPlayers: number, playerTypes: string[]) => {
    setLoading(true)
    setError(null)

    try {
      const info = await SplendorAPI.createGame(numPlayers, Date.now(), playerTypes)
      setGameInfo(info)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create game')
    } finally {
      setLoading(false)
    }
  }

  const handleNewGame = () => {
    if (gameInfo?.game_id) {
      SplendorAPI.deleteGame(gameInfo.game_id).catch(console.error)
    }
    setGameInfo(null)
    setError(null)
  }

  if (!gameInfo) {
    return (
      <div className="app">
        <SetupScreen
          onStartGame={handleStartGame}
          loading={loading}
          error={error}
        />
      </div>
    )
  }

  return (
    <div className="app">
      <GameBoard
        gameInfo={gameInfo}
        onGameUpdate={setGameInfo}
        onNewGame={handleNewGame}
      />
    </div>
  )
}

export default App
