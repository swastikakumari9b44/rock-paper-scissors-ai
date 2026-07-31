# 🪨📄✂️ Rock Paper Scissors AI

An interactive, full-stack Rock Paper Scissors application featuring a dynamic pattern-recognition AI backend built with Python and FastAPI, coupled with a glassmorphism web interface.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)

---

## 🌟 Overview

Unlike basic Rock Paper Scissors games that rely purely on random move generation, this project implements a **Markov Chain (N-gram) pattern recognition model**. The backend analyzes player move sequences, identifies recurring user habits, predicts their next move probabilistically, and plays the optimal counter strategy.

---

## ✨ Features

- **Adaptive AI Engine**: Tracks the player's last 4 moves to build an N-gram frequency map and adaptively counter predictable play styles.
- **RESTful Architecture**: Clean separation between a stateless Python FastAPI backend and the client interface.
- **Modern UI**: Dark-themed UI featuring glassmorphism design effects, responsive layouts, dynamic match feedback, and interactive animations.

---

## 🛠️ Tech Stack

- **Backend**: Python 3.8+, FastAPI, Uvicorn, Pydantic
- **Frontend**: HTML5, CSS3 (Flexbox, CSS Backdrop Filters), Vanilla JavaScript (Fetch API)

---

## 🚀 Getting Started

Follow these steps to set up and run the project on your local machine.

### 1. Prerequisites
Ensure you have Python installed on your system:
```bash
python --version