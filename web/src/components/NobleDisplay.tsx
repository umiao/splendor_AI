import type { Noble } from '../types'
import './NobleDisplay.css'

interface NobleDisplayProps {
  nobles: Noble[]
}

export function NobleDisplay({ nobles }: NobleDisplayProps) {
  return (
    <div className="noble-display card">
      <h3>Nobles ({nobles.length})</h3>
      <div className="nobles-list">
        {nobles.map(noble => (
          <div key={noble.id} className="noble-card">
            <div className="noble-points">{noble.points} VP</div>
            <div className="noble-requirements">
              {Object.entries(noble.requirements).map(([color, qty]) => (
                <div key={color} className="requirement">
                  {qty} {color}
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
