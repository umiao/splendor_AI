import { useState } from 'react'
import type { GemColor } from '../types'
import './TokenReturnModal.css'

interface TokenReturnModalProps {
  currentGems: Partial<Record<GemColor, number>>
  tokensToAdd: Partial<Record<GemColor, number>>
  onConfirm: (tokensToReturn: Partial<Record<GemColor, number>>) => void
  onCancel: () => void
}

const GEM_COLORS: GemColor[] = ['white', 'blue', 'green', 'red', 'black', 'gold']

const GEM_EMOJI: Record<GemColor, string> = {
  white: '⚪',
  blue: '🔵',
  green: '🟢',
  red: '🔴',
  black: '⚫',
  gold: '🟡'
}

const GEM_NAMES: Record<GemColor, string> = {
  white: 'Diamond',
  blue: 'Sapphire',
  green: 'Emerald',
  red: 'Ruby',
  black: 'Onyx',
  gold: 'Gold'
}

export function TokenReturnModal({ currentGems, tokensToAdd, onConfirm, onCancel }: TokenReturnModalProps) {
  const [tokensToReturn, setTokensToReturn] = useState<Partial<Record<GemColor, number>>>({})

  // Calculate totals
  const currentTotal = Object.values(currentGems).reduce((a, b) => a + b, 0)
  const addingTotal = Object.values(tokensToAdd).reduce((a, b) => a + b, 0)
  const futureTotal = currentTotal + addingTotal
  const needToReturn = futureTotal - 10
  const returningTotal = Object.values(tokensToReturn).reduce((a, b) => a + b, 0)

  const handleTokenClick = (color: GemColor) => {
    const currentReturn = tokensToReturn[color] || 0
    const available = (currentGems[color] || 0) + (tokensToAdd[color] || 0)

    if (currentReturn < available) {
      // Add one more to return
      setTokensToReturn({ ...tokensToReturn, [color]: currentReturn + 1 })
    } else {
      // Reset this color
      const newTokens = { ...tokensToReturn }
      delete newTokens[color]
      setTokensToReturn(newTokens)
    }
  }

  const handleConfirm = () => {
    if (returningTotal === needToReturn) {
      onConfirm(tokensToReturn)
    }
  }

  const canConfirm = returningTotal === needToReturn

  return (
    <div className="modal-overlay">
      <div className="modal-content">
        <h2>⚠️ Too Many Tokens!</h2>
        <p className="modal-description">
          You can only have 10 tokens. Choose {needToReturn} token{needToReturn > 1 ? 's' : ''} to return.
        </p>

        <div className="token-summary">
          <div className="summary-row">
            <span>Current tokens:</span>
            <strong>{currentTotal}</strong>
          </div>
          <div className="summary-row">
            <span>Adding:</span>
            <strong className="adding">+{addingTotal}</strong>
          </div>
          <div className="summary-row">
            <span>Would have:</span>
            <strong className="total">{futureTotal}</strong>
          </div>
          <div className="summary-row highlight">
            <span>Must return:</span>
            <strong className="need-return">{needToReturn}</strong>
          </div>
          <div className="summary-row">
            <span>Returning:</span>
            <strong className={returningTotal === needToReturn ? 'correct' : 'incorrect'}>
              {returningTotal}
            </strong>
          </div>
        </div>

        <div className="return-token-grid">
          {GEM_COLORS.map(color => {
            const willHave = (currentGems[color] || 0) + (tokensToAdd[color] || 0)
            const returning = tokensToReturn[color] || 0

            if (willHave === 0) return null

            return (
              <button
                key={color}
                className={`return-token-button ${returning > 0 ? 'selected' : ''}`}
                onClick={() => handleTokenClick(color)}
              >
                <div className="token-icon">{GEM_EMOJI[color]}</div>
                <div className="token-name">{GEM_NAMES[color]}</div>
                <div className="token-counts">
                  <span>Have: {willHave}</span>
                  {returning > 0 && (
                    <span className="returning-count">Return: {returning}</span>
                  )}
                </div>
              </button>
            )
          })}
        </div>

        {Object.keys(tokensToReturn).length > 0 && (
          <div className="return-summary">
            <strong>Returning:</strong>
            {Object.entries(tokensToReturn).map(([color, count]) => (
              <span key={color} className="return-chip">
                {GEM_EMOJI[color as GemColor]} {count}
              </span>
            ))}
          </div>
        )}

        <div className="modal-actions">
          <button
            className="confirm-btn"
            onClick={handleConfirm}
            disabled={!canConfirm}
          >
            Confirm Return
          </button>
          <button className="cancel-btn" onClick={onCancel}>
            Cancel Action
          </button>
        </div>
      </div>
    </div>
  )
}
