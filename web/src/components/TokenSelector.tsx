import { useState } from 'react'
import type { GemColor, Action } from '../types'
import { TokenReturnModal } from './TokenReturnModal'
import './TokenSelector.css'

interface TokenSelectorProps {
  bank: Partial<Record<GemColor, number>>
  legalActions: Action[]
  onSelectAction: (action: Action) => void
  disabled: boolean
  currentPlayerGems: Partial<Record<GemColor, number>>
}

const GEM_COLORS: GemColor[] = ['white', 'blue', 'green', 'red', 'black']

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

export function TokenSelector({ bank, legalActions, onSelectAction, disabled, currentPlayerGems }: TokenSelectorProps) {
  const [selectedTokens, setSelectedTokens] = useState<Partial<Record<GemColor, number>>>({})
  const [showReturnModal, setShowReturnModal] = useState(false)
  const [pendingAction, setPendingAction] = useState<Action | null>(null)

  const handleTokenClick = (color: GemColor) => {
    if (disabled) return

    const currentCount = selectedTokens[color] || 0
    const available = bank[color] || 0

    // Rules:
    // - Can take 3 different colors (1 each)
    // - Can take 2 same color (only if 4+ available)
    // - Can't take gold tokens directly

    if (color === 'gold') return

    const totalSelected = Object.values(selectedTokens).reduce((a, b) => a + b, 0)
    const colorsSelected = Object.keys(selectedTokens).length

    if (currentCount === 0) {
      // Selecting a new color
      if (totalSelected >= 3) {
        // Already have 3 tokens selected
        return
      }

      // Check if taking 2 same is valid
      if (colorsSelected === 0 && available >= 4) {
        // Can start with 2 of same color
        setSelectedTokens({ [color]: 2 })
      } else {
        // Take 1 of this color
        setSelectedTokens({ ...selectedTokens, [color]: 1 })
      }
    } else if (currentCount === 1) {
      // Already have 1 of this color
      if (colorsSelected === 1 && available >= 4 && totalSelected === 1) {
        // Can take 2nd of same color (only if it's the only selection)
        setSelectedTokens({ [color]: 2 })
      } else {
        // Remove this color
        const newTokens = { ...selectedTokens }
        delete newTokens[color]
        setSelectedTokens(newTokens)
      }
    } else if (currentCount === 2) {
      // Remove both
      const newTokens = { ...selectedTokens }
      delete newTokens[color]
      setSelectedTokens(newTokens)
    }
  }

  const handleTakeTokens = () => {
    if (disabled || Object.keys(selectedTokens).length === 0) return

    // Find matching legal action
    const matchingAction = legalActions.find(action => {
      if (action.type !== 'take_tokens' || !action.tokens) return false

      // Check if tokens match
      const actionTokens = action.tokens
      const selectedKeys = Object.keys(selectedTokens)
      const actionKeys = Object.keys(actionTokens)

      if (selectedKeys.length !== actionKeys.length) return false

      return selectedKeys.every(color => {
        const c = color as GemColor
        return actionTokens[c] === selectedTokens[c]
      })
    })

    if (matchingAction) {
      // Check if taking these tokens would exceed 10
      const currentTotal = Object.values(currentPlayerGems).reduce((a, b) => a + b, 0)
      const addingTotal = Object.values(selectedTokens).reduce((a, b) => a + b, 0)

      if (currentTotal + addingTotal > 10) {
        // Show modal to choose which tokens to return
        setPendingAction(matchingAction)
        setShowReturnModal(true)
      } else {
        // Can take directly
        onSelectAction(matchingAction)
        setSelectedTokens({})
      }
    }
  }

  const handleConfirmReturn = (tokensToReturn: Partial<Record<GemColor, number>>) => {
    // TODO: Need to implement token return in the action
    // For now, just execute the action and let the backend handle it
    if (pendingAction) {
      onSelectAction(pendingAction)
      setSelectedTokens({})
      setPendingAction(null)
      setShowReturnModal(false)
    }
  }

  const handleCancelReturn = () => {
    setShowReturnModal(false)
    setPendingAction(null)
  }

  const handleClear = () => {
    setSelectedTokens({})
  }

  const totalSelected = Object.values(selectedTokens).reduce((a, b) => a + b, 0)
  const canTakeTokens = totalSelected > 0 && legalActions.some(action => {
    if (action.type !== 'take_tokens' || !action.tokens) return false
    const actionTokens = action.tokens
    const selectedKeys = Object.keys(selectedTokens)
    const actionKeys = Object.keys(actionTokens)
    if (selectedKeys.length !== actionKeys.length) return false
    return selectedKeys.every(color => {
      const c = color as GemColor
      return actionTokens[c] === selectedTokens[c]
    })
  })

  return (
    <>
      {showReturnModal && (
        <TokenReturnModal
          currentGems={currentPlayerGems}
          tokensToAdd={selectedTokens}
          onConfirm={handleConfirmReturn}
          onCancel={handleCancelReturn}
        />
      )}

      <div className="token-selector card">
        <h3>Take Tokens</h3>
      <p className="token-rules">
        Take 3 different gems OR 2 of the same (if 4+ available)
      </p>

      <div className="token-grid">
        {GEM_COLORS.map(color => {
          const available = bank[color] || 0
          const selected = selectedTokens[color] || 0
          const canTake2 = available >= 4

          return (
            <button
              key={color}
              className={`token-button ${selected > 0 ? 'selected' : ''} ${disabled || available === 0 ? 'disabled' : ''}`}
              onClick={() => handleTokenClick(color)}
              disabled={disabled || available === 0}
            >
              <div className="token-icon">{GEM_EMOJI[color]}</div>
              <div className="token-name">{GEM_NAMES[color]}</div>
              <div className="token-info">
                <span className="available">Available: {available}</span>
                {canTake2 && <span className="can-take-2">(can take 2)</span>}
              </div>
              {selected > 0 && (
                <div className="selected-count">Selected: {selected}</div>
              )}
            </button>
          )
        })}
      </div>

      {totalSelected > 0 && (
        <div className="token-selection-summary">
          <div className="selected-tokens">
            <strong>Selected:</strong>
            {Object.entries(selectedTokens).map(([color, count]) => (
              <span key={color} className="selected-token-chip">
                {GEM_EMOJI[color as GemColor]} {count}
              </span>
            ))}
          </div>

          <div className="selection-actions">
            <button
              className="take-tokens-btn"
              onClick={handleTakeTokens}
              disabled={!canTakeTokens}
            >
              Take Tokens
            </button>
            <button
              className="clear-btn"
              onClick={handleClear}
            >
              Clear
            </button>
          </div>
        </div>
      )}
      </div>
    </>
  )
}
