# 🪨📄✂️ Rock Paper Scissors AI

An interactive, full-stack Rock Paper Scissors application featuring an **adaptive pattern-recognition AI** built with Python and FastAPI, coupled with a glassmorphism web interface.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## 🌟 Overview

Unlike basic Rock Paper Scissors games that rely purely on random moves, this project implements a **Markov Chain (N-gram) pattern recognition model**. The backend analyzes the player's last 4 moves to build an n-gram frequency map and adaptively counter predictable play styles.

**Key Innovation**: The AI learns from player patterns in real-time, making it progressively harder to beat as the game continues.

---

## ✨ Features

- **Adaptive AI Engine** 🤖: Tracks player's last 4 moves to build n-gram frequency maps
- **Pattern Recognition**: Uses Markov Chain analysis to predict next moves
- **RESTful API**: FastAPI backend with clean separation of concerns
- **Modern UI**: Dark-themed glassmorphism design with responsive layouts
- **Real-time Feedback**: Dynamic match results and AI decision transparency
- **Cross-origin Support**: CORS-enabled for flexible frontend integration

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|----------|
| **Backend** | Python 3.8+, FastAPI, Uvicorn, Pydantic |
| **Frontend** | HTML5, CSS3 (Glassmorphism), Vanilla JavaScript |
| **AI Model** | N-gram (Markov Chain) Pattern Recognition |

---

## 📁 Project Structure

```
rock-paper-scissors-ai/
├── backend/                    # FastAPI application
│   ├── game_logic.py          # AI engine (n-gram pattern recognition)
│   ├── main.py                # FastAPI routes and server config
│   ├── requirements.txt        # Python dependencies
│   └── README.md              # Backend setup instructions
├── frontend/                  # Web interface
│   ├── index.html             # Main page
│   ├── styles.css             # Glassmorphism styling
│   └── script.js              # Game logic and API calls
├── test_module.py             # Unit tests
├── requirements.txt           # Root-level dependencies
├── .gitignore                 # Git ignore rules
└── README.md                  # This file
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- A modern web browser
- Git

### Installation & Setup

#### Backend Setup

```bash
# Clone the repository
git clone https://github.com/swastikakumari9b44/rock-paper-scissors-ai.git
cd rock-paper-scissors-ai

# Create a virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the backend server
cd backend
uvicorn main:app --reload

# Server runs at http://127.0.0.1:8000
```

#### Frontend Setup

```bash
# In a new terminal (keep backend running)
# Navigate to the frontend directory
cd frontend

# Open in a web browser
# Option 1: Direct file open
open index.html  # macOS
# or
start index.html  # Windows
# or
xdg-open index.html  # Linux

# Option 2: Use a local server (recommended for development)
python -m http.server 3000
# Then visit http://127.0.0.1:3000
```

---

## 🎮 How to Play

1. **Start the backend**: Run the FastAPI server (see instructions above)
2. **Open the frontend**: Navigate to the frontend `index.html` in your browser
3. **Make your move**: Click Rock, Paper, or Scissors
4. **Watch the AI**: The AI adapts to your patterns over time
5. **Track stats**: View win/loss/draw counts

---

## 🧠 How the AI Works

### N-gram Pattern Recognition

The AI uses a **Markov Chain (N-gram) model** to predict your next move:

1. **Memory Tracking**: Stores your last 4 moves
2. **Pattern Analysis**: Builds a frequency map of your move sequences
3. **Prediction**: Calculates the most likely next move based on patterns
4. **Counter Strategy**: Plays the winning move against your predicted move

### Example

If your move history is: `[Rock, Rock, Paper, Scissors]`

- The AI builds a frequency table of 4-move sequences
- It predicts your next move based on historical patterns
- It counters accordingly (e.g., if it predicts Paper, it plays Scissors)

---

## 📚 API Documentation

### Base URL
```
http://127.0.0.1:8000
```

### Endpoints

#### `POST /play`
Make a move and get the AI's response.

**Request:**
```json
{
  "player_move": "rock"
}
```

**Response:**
```json
{
  "player_move": "rock",
  "ai_move": "paper",
  "result": "ai_wins",
  "message": "Paper covers Rock! AI wins!"
}
```

**Possible Results:**
- `player_wins`
- `ai_wins`
- `draw`

#### `GET /stats`
Get current game statistics.

**Response:**
```json
{
  "total_games": 42,
  "player_wins": 15,
  "ai_wins": 20,
  "draws": 7,
  "win_rate": 0.357
}
```

#### `POST /reset`
Reset game statistics and AI memory.

**Response:**
```json
{
  "message": "Game reset successfully",
  "stats": {
    "total_games": 0,
    "player_wins": 0,
    "ai_wins": 0,
    "draws": 0
  }
}
```

---

## 🧪 Testing

Run the test suite:

```bash
python test_module.py
```

**Test Coverage:**
- AI initialization
- Move validation
- AI response generation
- Pattern recognition logic

---

## 🔧 Configuration

### Backend Configuration (backend/main.py)

Adjust these settings:

```python
# CORS configuration
ALLOWED_ORIGINS = ["*"]  # Change to specific domains for production

# Model settings
N_GRAM_SIZE = 4  # Number of moves to remember
```

### Frontend Configuration (frontend/script.js)

```javascript
// API endpoint
const API_URL = "http://127.0.0.1:8000";
```

---

## 🐛 Troubleshooting

### Backend won't start
```bash
# Make sure port 8000 is available
# Or specify a different port:
uvicorn main:app --reload --port 8001
```

### CORS errors in browser
- Ensure backend is running with CORS enabled
- Check that `ALLOWED_ORIGINS` includes your frontend URL

### AI always plays randomly early on
- This is expected! The AI needs at least 4 moves to build patterns
- Play more rounds to see adaptive behavior

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License — see the LICENSE file for details.

---

## 🙌 Acknowledgments

- **N-gram / Markov Chain**: Classical pattern recognition technique
- **FastAPI**: Modern, fast Python web framework
- **Glassmorphism UI**: Modern design trend for elegant interfaces

---

## 📧 Contact

Questions or feedback? Open an issue on GitHub or reach out to [@swastikakumari9b44](https://github.com/swastikakumari9b44)

---

**Enjoy the game, and may the odds be in your favor! 🎲**
