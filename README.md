# Snake Game

A classic Snake game implemented with a Python Flask backend and an HTML/JavaScript frontend.

## Project Structure

```
snake_game/
├── backend/
│   ├── app.py            # Flask application serving API and static files
│   ├── game.py           # Game logic (Snake, Food, Scoreboard, Game state)
│   ├── requirements.txt  # Python dependencies
│   └── venv/             # Python virtual environment (excluded via .gitignore)
└── frontend/
    └── static/
        ├── index.html    # Main game page
        ├── styles.css    # Styles for canvas and controls
        └── snake.js      # Frontend game logic and rendering
```

## Features

- **Menu Screen**: Shows title and instructions before starting
- **Automatic Movement**: Snake moves automatically once the game starts
- **Controls**:
  - **Arrow Keys**: Change snake direction
  - **SPACE**: Start game
  - **P**: Pause/Resume game
  - **R**: Restart after game over
  - **Buttons**: Clickable Start, Pause, Restart controls
- **Game States**:
  - `menu`, `playing`, `paused`, `game_over`
- **Score Tracking**: Current score and high score
- **Collision Detection**: Self-collision and wall collision reset the game
- **Responsive UI**: Canvas resizing and styled controls

## Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/snake-game.git
   cd snake-game/backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate      # macOS/Linux
   ```

3. Install dependencies:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

### Running the Game

1. Start the Flask server:
   ```bash
   python app.py
   ```
2. Open your browser and navigate to:
   ```
   http://127.0.0.1:5000/
   ```
3. Use the on-screen buttons or keyboard to play.

## Usage

- **Start**: Press **SPACE** or click **Start Game**
- **Move**: Use **Arrow Keys**
- **Pause/Resume**: Press **P** or click **Pause/Resume**
- **Restart**: Press **R** or click **Restart Game**

## Customization

- Change canvas size by editing `CANVAS_WIDTH` and `CANVAS_HEIGHT` in `snake.js` and `WIDTH`, `HEIGHT` in `game.py`.
- Adjust speed by modifying the interval in `startGameLoop()`.

## License

This project is open source and available under the MIT License.
