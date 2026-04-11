import type { Player } from '../types'
import './PlayerArea.css'

interface PlayerAreaProps {
  player: Player
  isCurrentPlayer: boolean
}

export function PlayerArea({ player, isCurrentPlayer }: PlayerAreaProps) {
  return (
    <div className={`player-area card ${isCurrentPlayer ? 'current-player' : ''}`}>
      <div className="player-header">
        <h3>Player {player.id + 1}</h3>
        <div className="player-score">{player.score} VP</div>
      </div>

      <div className="player-section">
        <h4>Gems</h4>
        <div className="player-gems">
          {Object.entries(player.gems)
            .filter(([_, qty]) => qty > 0)
            .map(([color, qty]) => (
              <div key={color} className="gem-item">
                {qty} {color}
              </div>
            ))}
        </div>
      </div>

      <div className="player-section">
        <h4>Bonuses</h4>
        <div className="player-bonuses">
          {Object.entries(player.bonuses)
            .filter(([_, qty]) => qty > 0)
            .map(([color, qty]) => (
              <div key={color} className="bonus-item">
                {qty} {color}
              </div>
            ))}
        </div>
      </div>

      <div className="player-section">
        <h4>Cards: {player.cards.length}</h4>
        <div className="mini-cards">
          {player.cards.slice(-3).map((card, idx) => (
            <div key={idx} className="mini-card">
              {card.points}VP - {card.bonus}
            </div>
          ))}
        </div>
      </div>

      <div className="player-section">
        <h4>Reserved: {player.reserved.length}/3</h4>
        {player.reserved.length > 0 && (
          <div className="reserved-cards">
            {player.reserved.map((card, idx) => (
              <div key={idx} className="reserved-card">
                <div className="reserved-card-header">
                  <span className="card-tier">T{card.tier}</span>
                  <span className="card-points">{card.points}VP</span>
                </div>
                <div className="card-bonus-small">{card.bonus}</div>
                <div className="card-cost-small">
                  {Object.entries(card.cost).map(([color, qty]) => (
                    <span key={color} className="cost-small">
                      {qty}{color[0].toUpperCase()}
                    </span>
                  ))}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="player-section">
        <h4>Nobles: {player.nobles.length}</h4>
      </div>
    </div>
  )
}
