import type { Card, Action } from '../types'
import './CardTable.css'

interface CardTableProps {
  visibleCards: { [tier: string]: (Card | null)[] }
  deckRemaining: { [tier: string]: number }
  legalActions: Action[]
  selectedAction: Action | null
  onSelectAction: (action: Action) => void
  disabled: boolean
}

export function CardTable({
  visibleCards,
  deckRemaining,
  legalActions,
  selectedAction,
  onSelectAction,
  disabled
}: CardTableProps) {
  const tiers = [3, 2, 1] // Display from highest to lowest

  const isActionAvailable = (tier: number, position: number, type: 'buy' | 'reserve') => {
    return legalActions.some(
      a => a.type === type && a.tier === tier && a.position === position
    )
  }

  const getAction = (tier: number, position: number, type: 'buy' | 'reserve') => {
    return legalActions.find(
      a => a.type === type && a.tier === tier && a.position === position
    )
  }

  const isSelected = (action: Action) => {
    return selectedAction?.action_id === action.action_id
  }

  return (
    <div className="card-table card">
      <h3>Development Cards</h3>
      {tiers.map(tier => (
        <div key={tier} className="card-tier">
          <div className="tier-header">
            <span className="tier-label">Tier {tier}</span>
            <span className="deck-count">Deck: {deckRemaining[tier] || 0}</span>
          </div>

          <div className="card-row">
            {visibleCards[tier]?.map((card, position) => (
              <div key={position} className="card-slot">
                {card ? (
                  <div className="game-card">
                    <div className="card-header">
                      <span className="card-points">{card.points} VP</span>
                      <span className="card-bonus">{card.bonus}</span>
                    </div>
                    <div className="card-cost">
                      {Object.entries(card.cost).map(([color, qty]) => (
                        <div key={color} className="cost-item">
                          {qty} {color}
                        </div>
                      ))}
                    </div>

                    {!disabled && (
                      <div className="card-actions">
                        {isActionAvailable(tier, position, 'buy') && (
                          <button
                            className={`action-btn buy-btn ${isSelected(getAction(tier, position, 'buy')!) ? 'selected' : ''}`}
                            onClick={() => onSelectAction(getAction(tier, position, 'buy')!)}
                          >
                            Buy
                          </button>
                        )}
                        {isActionAvailable(tier, position, 'reserve') && (
                          <button
                            className={`action-btn reserve-btn ${isSelected(getAction(tier, position, 'reserve')!) ? 'selected' : ''}`}
                            onClick={() => onSelectAction(getAction(tier, position, 'reserve')!)}
                          >
                            Reserve
                          </button>
                        )}
                      </div>
                    )}
                  </div>
                ) : (
                  <div className="empty-slot">Empty</div>
                )}
              </div>
            ))}
          </div>
        </div>
      ))}
    </div>
  )
}
