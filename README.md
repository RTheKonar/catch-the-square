# Catch the Square

Catch the Square is a 2D arcade game developed in Python using Pygame. Players control a horizontal paddle to catch falling red squares, earn points, and survive as the game becomes progressively more challenging. Rare yellow squares provide randomly assigned power-ups.

## Features

- **Score Tracking:** Each successfully caught red square increases the score by one.
- **Progressive Difficulty:** Red squares fall faster as the score increases.
- **Shrinking Paddle:** The paddle's width decreases by 20 pixels every 15 points, subject to a minimum width of 60 pixels.
- **Lives System:** Players begin with three lives and lose one whenever a red square is missed.
- **Random Power-ups:** Yellow squares may appear after the player reaches 20 points. Catching one provides a randomly selected upgrade:
  - An additional life.
  - An increase in paddle width.
  - An increase in paddle movement speed.
- **Dynamic Yellow Squares:** Yellow squares move diagonally and reverse their horizontal direction halfway down the screen.
- **Persistent High Scores:** The highest score is saved locally and retained between sessions.
- **Restart and Reset:** Players can restart after Game Over or reset during gameplay.
- **Difficulty Levels:** Players can select difficulty level
## Technologies Used

- Python
- Pygame Community Edition (`pygame-ce`)
- Git and GitHub

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/RTheKonar/catch-the-square.git
cd catch-the-square
```

**2. Create a virtual environment**

```bash
python3 -m venv .venv
```

**3. Activate the environment**

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows:

```cmd
.venv\Scripts\activate
```

**4. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

## Running the Game

```bash
python CatchTheSquarev02.py
```

## Controls

| Control | Action |
|---|---|
| Left Arrow | Move paddle left |
| Right Arrow | Move paddle right |
| R | Reset the game |
| Mouse Click | Activate Reset or Restart button |
| Esc | Exit the game |

## Gameplay

The objective is to catch as many falling red squares as possible without exhausting all three lives.

The difficulty increases through two mechanisms: progressively faster falling squares and a shrinking paddle. The paddle starts at 160 pixels wide and decreases in width every 15 points.

Once the score reaches 20, rare yellow squares become eligible to appear. These move diagonally, change horizontal direction midway, and provide random upgrades when caught. Missing a yellow square carries no penalty.

The game ends when the player loses all remaining lives. The player can restart without closing the application, while the high score is preserved.

## Project Structure

```text
catch-the-square/
├── CatchTheSquarev02.py
├── requirements.txt
├── README.md
└── .gitignore
```

The local virtual environment and high-score files are excluded from version control.

## Future Improvements

- Sound effects and background music.
- Improved animations and visual effects.
- Additional obstacles and power-ups.
- Mobile-compatible controls.
- Standalone application packaging.

## Version History
### v1.2.0
- Added different levels of difficulty
  
### v1.1.0
- Added rare yellow squares with random power-ups.
- Implemented progressive paddle shrinking.
- Introduced smoother falling-speed progression.
- Added an in-game reset option.
- Improved gameplay and collision handling.

### v1.0.0
- Initial playable release.
- Implemented paddle movement, falling squares, scoring, lives, persistent high scores, and Game Over functionality.

## About

This project was developed to explore Python game development and fundamental programming concepts, including event handling, collision detection, game loops, state management, randomised mechanics, file persistence, and version control.
