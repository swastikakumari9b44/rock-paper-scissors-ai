# 🪨📄✂️ Rock Paper Scissors AI - Backend

An adaptive Rock Paper Scissors AI backend built with **FastAPI** and **Pydantic**, featuring pattern-recognition via N-gram (Markov Chain) models.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [AI Logic](#ai-logic)
- [Testing](#testing)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)

---

## 🌟 Overview

The backend implements a **Markov Chain (N-gram) pattern recognition model** that learns from player behavior in real-time. Rather than playing randomly, the AI predicts the player's next move based on their historical move sequence and counters accordingly.

**Key Insight**: The longer the game continues, the better the AI becomes at predicting patterns.

---

## ✨ Features

- **Adaptive AI**: Uses N-gram frequency analysis to predict player moves
- **RESTful API**: Clean, stateless endpoints with FastAPI
- **Type Safety**: Full Pydantic model validation
- **CORS Support**: Ready for cross-origin frontend integration
- **Game Statistics**: Track wins, losses, draws, and win rates
- **Reset Capability**: Clear AI memory and stats on demand

---

## 🛠️ Tech Stack

- **Framework**: FastAPI 0.104.1
- **ASGI Server**: Uvicorn 0.24.0
- **Data Validation**: Pydantic 2.5.0
- **Python Version**: 3.8+

---

## 🚀 Getting Started

### Prerequisites

```bash
python --version  # Should be 3.8 or higher
```

### Installation

```bash
# Navigate to backend directory
cd backend

# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r ../requirements.txt
```

### Running the Server

```bash
# Start the development server with auto-reload
uvicorn main:app --reload

# Or specify a custom port
uvicorn main:app --reload --port 8001

# For production (without auto-reload)
uvicorn main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://127.0.0.1:8000`

### Interactive API Documentation

FastAPI automatically generates interactive docs:

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

---

## 📁 Project Structure

```
backend/
├── main.py                # FastAPI application & routes
├── game_logic.py          # AI engine (n-gram pattern recognition)
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

### File Descriptions

| File | Purpose |
|------|----------|
| `main.py` | FastAPI server, routes, CORS config, game statistics |
| `game_logic.py` | Core AI engine using N-gram pattern recognition |
| `requirements.txt` | Python package dependencies |

---

## 🔌 API Endpoints

### 1. POST /play
**Make a move and get AI response**

**Request:**
```json
{
  "player_move": "rock"
}
```

**Valid moves:** `"rock"`, `"paper"`, `"scissors"`

**Response (200 OK):**
```json
{
  "player_move": "rock",
  "ai_move": "paper",
  "result": "ai_wins",
  "message": "Paper covers Rock! AI wins!"
}
```

**Response (400 Bad Request):**
```json
{
  "detail": "Invalid move. Choose from: rock, paper, scissors"
}
```

**Result values:**
- `"player_wins"` — Player wins the round
- `"ai_wins"` — AI wins the round
- `"draw"` — Both players chose the same move

---

### 2. GET /stats
**Retrieve game statistics**

**Response (200 OK):**
```json
{
  "total_games": 42,
  "player_wins": 15,
  "ai_wins": 20,
  "draws": 7,
  "win_rate": 0.357
}
```

**Fields:**
- `total_games` — Total rounds played
- `player_wins` — Rounds won by player
- `ai_wins` — Rounds won by AI
- `draws` — Rounds ended in a draw
- `win_rate` — Player's win rate (0.0 to 1.0)

---

### 3. POST /reset
**Reset game statistics and AI memory**

**Response (200 OK):**
```json
{
  "message": "Game reset successfully",
  "stats": {
    "total_games": 0,
    "player_wins": 0,
    "ai_wins": 0,
    "draws": 0,
    "win_rate": 0.0
  }
}
```

---

### 4. GET /health
**Health check endpoint**

**Response (200 OK):**
```json
{
  "status": "healthy"
}
```

---

## 🧠 AI Logic

### How N-gram Pattern Recognition Works

The AI maintains a **history of the last 4 player moves** and uses it to predict the next move:

#### Step 1: Move History Tracking
```python
player_moves = [rock, rock, paper, scissors]
```

#### Step 2: N-gram Frequency Map
The AI builds a frequency table of move sequences:
```
(rock, rock, paper) → followed by scissors 80% of the time
(rock, rock, paper) → followed by rock 20% of the time
```

#### Step 3: Prediction
Given the last 3 moves `[rock, rock, paper]`, predict the next move:
- **Predicted move**: `scissors` (80% probability)

#### Step 4: Counter Strategy
```
If predicted_move == scissors:
    ai_move = rock  # Rock beats scissors
```

### Algorithm Pseudocode

```python
def predict_next_move(move_history):
    # Get last 3 moves (n-gram of size 3)
    context = move_history[-3:]
    
    # Look up frequencies for this context
    if context in frequency_map:
        # Get most common next move
        predicted = frequency_map[context].most_common(1)
    else:
        # If context not seen, default to random
        predicted = random_choice()
    
    return predicted

def counter_move(predicted_move):
    counters = {
        "rock": "paper",      # Paper covers rock
        "paper": "scissors",  # Scissors cuts paper
        "scissors": "rock"    # Rock crushes scissors
    }
    return counters[predicted_move]
```

---

## 🧪 Testing

### Run Tests

```bash
# From project root
python test_module.py
```

### Test Coverage

The test suite validates:
- ✅ AI initialization
- ✅ Move validation
- ✅ AI response generation
- ✅ Pattern recognition logic
- ✅ Win/loss/draw determination

### Adding New Tests

Edit `test_module.py` to add test cases:

```python
def test_custom_logic():
    """Test description."""
    ai = RockPaperScissorsAI()
    result = ai.some_method()
    assert result == expected_value
    print("✓ Test passed")
```

---

## ⚙️ Configuration

### CORS Settings (main.py)

Control which origins can access the API:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to specific domains in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**For Production:**
```python
allow_origins=["https://yourdomain.com", "https://www.yourdomain.com"]
```

### AI Configuration (game_logic.py)

Adjust AI behavior:

```python
class RockPaperScissorsAI:
    def __init__(self, n_gram_size=4):
        self.n_gram_size = 4  # Number of moves to remember
        self.move_history = []
        self.frequency_map = {}
```

**Tuning:**
- **Larger `n_gram_size`** → Remembers longer patterns, better long-term prediction
- **Smaller `n_gram_size`** → More responsive to recent changes

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Use a different port
uvicorn main:app --reload --port 8001

# Or find and kill the process using port 8000
# macOS/Linux:
lsof -i :8000 | grep LISTEN
kill -9 <PID>

# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Import Errors
```bash
# Ensure you're in the virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate      # Windows

# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### CORS Errors in Frontend
**Error:** `Access to XMLHttpRequest blocked by CORS policy`

**Solution:**
1. Ensure backend is running
2. Check `allow_origins` in `main.py`
3. Verify frontend URL is in the allowed list

### AI Always Plays Randomly
**Expected Behavior:** The AI plays somewhat randomly during the first 4 moves because it hasn't built enough history yet.

**To see adaptation:** Play at least 10-20 rounds and you'll notice the AI starts predicting patterns.

---

## 🔒 Security Considerations

### For Production Deployment:

1. **CORS**: Restrict to specific domains
   ```python
   allow_origins=["https://yourdomain.com"]
   ```

2. **Rate Limiting**: Add rate limiting middleware
   ```python
   from slowapi import Limiter
   limiter = Limiter(key_func=get_remote_address)
   app.state.limiter = limiter
   ```

3. **HTTPS**: Use HTTPS in production
   ```bash
   uvicorn main:app --ssl-keyfile=key.pem --ssl-certfile=cert.pem
   ```

4. **Environment Variables**: Store config in `.env`
   ```bash
   ALLOWED_ORIGINS=https://yourdomain.com
   DEBUG=False
   ```

---

## 📚 Dependencies

| Package | Version | Purpose |
|---------|---------|----------|
| fastapi | 0.104.1 | Web framework |
| uvicorn | 0.24.0 | ASGI server |
| pydantic | 2.5.0 | Data validation |
| python-multipart | 0.0.6 | Form parsing |

---

## 🤝 Contributing

To contribute improvements:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Add tests for new functionality
4. Run tests: `python test_module.py`
5. Commit: `git commit -m "Add my feature"`
6. Push: `git push origin feature/my-feature`
7. Create a Pull Request

---

## 📧 Support

Encounter issues? 
- Check the [Troubleshooting](#troubleshooting) section
- Open an issue on GitHub
- Review FastAPI docs: https://fastapi.tiangolo.com

---

## 📝 License

This project is licensed under the MIT License.

---

**Happy coding! 🚀**
