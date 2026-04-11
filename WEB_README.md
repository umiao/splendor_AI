# Splendor Web Prototype

A playable 2-player Splendor game in your browser with AI opponent support.

## 🚀 Quick Start

### 1. Start the API Server (Terminal 1)

```bash
# Windows
start_api.bat

# Or manually:
python api/app.py
```

The API will run at `http://localhost:5000`

### 2. Start the Web App (Terminal 2)

```bash
# Windows
start_web.bat

# Or manually:
cd web
npm install
npm run dev
```

The web app will run at `http://localhost:3000`

### 3. Open your browser

Navigate to `http://localhost:3000` and start playing!

---

## 🎮 How to Play

### Setup
1. Choose number of players (2-4)
2. Select player types:
   - **Human**: You control this player
   - **AI (Random)**: Makes random legal moves
   - **AI (Greedy)**: Prioritizes high-value cards
3. Click "Start Game"

### Gameplay
- **Current Player** is highlighted in gold
- **Buy Card**: Click "Buy" on a card you can afford
- **Reserve Card**: Click "Reserve" to save a card for later (get 1 gold token)
- **Take Tokens**: Available actions shown in the actions panel
- **AI Move**: Let the AI play for the current player

### Winning
- First player to reach **15 Victory Points** triggers the final round
- All players get equal turns, then highest score wins
- Tiebreaker: Fewest cards purchased

---

## 🏗️ Architecture

```
Frontend (React + TypeScript)
    ↓ HTTP
Flask API Server
    ↓ Python
Splendor Game Engine
```

### Frontend (`web/`)
- **React 18** with TypeScript
- **Vite** for fast development
- **Component-based** architecture
- Communicates with Flask API

### Backend (`api/`)
- **Flask** REST API
- **CORS** enabled for local development
- Manages game state in memory
- Provides endpoints for game actions

### Engine (`engine/`)
- **Pure Python** game logic
- **Deterministic** and reproducible
- **Gym-like** interface
- **Modular** and extensible

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/game/new` | Create new game |
| `GET` | `/api/game/<id>` | Get game state |
| `GET` | `/api/game/<id>/legal-actions` | Get legal actions |
| `POST` | `/api/game/<id>/action` | Execute action |
| `POST` | `/api/game/<id>/ai-move` | AI makes move |
| `DELETE` | `/api/game/<id>/delete` | Delete game |

---

## 🛠️ Development

### Frontend Development

```bash
cd web

# Install dependencies
npm install

# Start dev server (with hot reload)
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Lint code
npm run lint
```

### API Development

```bash
# Install dependencies
pip install -r requirements.txt

# Start Flask development server
python api/app.py
```

The Flask server runs with `debug=True`, so it auto-reloads on code changes.

### Testing

```bash
# Test engine
pytest tests/ -v

# Test with coverage
pytest tests/ --cov=engine --cov-report=html
```

---

## 🎨 UI Components

### Core Components

- **SetupScreen**: Game configuration
- **GameBoard**: Main game view
- **CardTable**: Display development cards
- **TokenBank**: Show available tokens
- **NobleDisplay**: Show nobles
- **PlayerArea**: Individual player state

### Features

- ✅ Responsive layout
- ✅ Real-time game state updates
- ✅ Visual action selection
- ✅ Current player highlighting
- ✅ Game over screen
- ✅ Error handling

---

## 🔧 Configuration

### API Port

Edit `api/app.py`:
```python
app.run(debug=True, port=5000)  # Change port here
```

### Frontend Port

Edit `web/vite.config.ts`:
```typescript
server: {
  port: 3000,  // Change port here
  proxy: {
    '/api': {
      target: 'http://localhost:5000',  // Update API URL
    }
  }
}
```

---

## 🐛 Troubleshooting

### API Server Won't Start

```bash
# Check if port 5000 is in use
netstat -ano | findstr :5000

# Kill process using port
taskkill /PID <PID> /F
```

### Frontend Build Errors

```bash
cd web

# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

### CORS Errors

Make sure both servers are running:
- API: `http://localhost:5000`
- Web: `http://localhost:3000`

---

## 📝 Future Enhancements

- [ ] Persistent game storage (Redis/Database)
- [ ] Multiplayer over network
- [ ] Game replay viewer
- [ ] Better card images (use actual assets)
- [ ] Sound effects
- [ ] Animations
- [ ] Mobile responsive design
- [ ] Tournament mode
- [ ] Advanced AI (MCTS, RL)

---

## 📄 License

Internal research project

---

## 🤝 Contributing

This is a prototype. For production use:
1. Add authentication
2. Use a proper database
3. Add WebSocket for real-time multiplayer
4. Implement rate limiting
5. Add comprehensive error handling
6. Write integration tests
