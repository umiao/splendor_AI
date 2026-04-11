import type { GemColor } from '../types'
import './TokenBank.css'

interface TokenBankProps {
  bank: Partial<Record<GemColor, number>>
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

export function TokenBank({ bank }: TokenBankProps) {
  return (
    <div className="token-bank card">
      <h3>Token Bank</h3>
      <div className="tokens">
        {GEM_COLORS.map(color => (
          <div key={color} className="token-row">
            <span className="token-icon">{GEM_EMOJI[color]}</span>
            <span className="token-count">{bank[color] || 0}</span>
          </div>
        ))}
      </div>
    </div>
  )
}
