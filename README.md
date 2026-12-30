# Translation Game

A voice-controlled English vocabulary game built with Python. Translate Russian words into English by speaking into your microphone, improve your vocabulary, and test your language skills across six difficulty levels.

## Features

- **Voice Recognition** — speak your answers instead of typing them.
- **Automatic Translation** — recognized speech is translated into Russian.
- **Six Difficulty Levels** — A1, A2, B1, B2, C1 and C2.
- **Scoring System** — earn points for every correct answer.
- **Bonus Points** — get an extra point for every three consecutive correct answers.
- **Limited Attempts** — each game consists of a maximum of three rounds.
- **Error Tracking** — the game ends after three mistakes.
- **Random Vocabulary** — words are selected randomly without repetition during a game.
- **Game Statistics** — review your score, accuracy and best answer streak.

## Technologies

- Python 3
- SpeechRecognition — speech recognition.
- SoundDevice — audio recording.
- SciPy — audio file processing.
- Google Translate — automatic translation.
- NumPy — numerical operations.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/translation-game.git
cd translation-game
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the game

```bash
python main.py
```

## How to Play

1. Launch the application.
2. Select an English proficiency level.
3. Read the Russian word displayed on the screen.
4. Speak its English translation into your microphone.
5. Wait for speech recognition and answer verification.
6. Earn points and try to achieve the best result!

## Difficulty Levels

| Level | Description |
|:---:|---|
| A1 | Beginner |
| A2 | Elementary |
| B1 | Intermediate |
| B2 | Upper-Intermediate |
| C1 | Advanced |
| C2 | Proficiency |

## Game Rules

- Each correct answer gives **1 point**.
- Every three consecutive correct answers give **1 bonus point**.
- Each incorrect answer counts as a mistake.
- A maximum of **3 attempts** is allowed.
- The game ends after **3 mistakes**.
- Previously selected words cannot appear again during the same session.

## Requirements

The application requires:
- Python 3.9 or newer.
- A working microphone.
- An active internet connection for online speech recognition and translation.

## Project Structure

```text
translation-game/
├── main.py
├── words.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Future Improvements

- Add more vocabulary to each difficulty level.
- Introduce different game modes.
- Save player statistics between sessions.
- Add pronunciation evaluation.
- Implement a graphical user interface.

## Author

Created as a Python learning project.

---

*Practice English, improve your vocabulary, and challenge yourself!* 
