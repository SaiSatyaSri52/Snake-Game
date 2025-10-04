import os
from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
from game import SnakeGame

# Compute absolute path to frontend/static
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_STATIC = os.path.abspath(os.path.join(BASE_DIR, '..', 'frontend', 'static'))

print(f"Serving static files from: {FRONTEND_STATIC}")  # debug

app = Flask(
    __name__,
    static_folder=FRONTEND_STATIC,
    static_url_path=''
)
CORS(app)

# Create game instance
game = SnakeGame()

@app.route('/')
def serve_index():
    """Serve the main game page"""
    return app.send_static_file('index.html')

@app.route('/api/game', methods=['GET'])
def get_game_state():
    """Get current game state"""
    return jsonify(game.get_state())

@app.route('/api/start', methods=['POST'])
def start_game():
    """Start/restart the game"""
    game.start_game()
    return jsonify(game.get_state())

@app.route('/api/pause', methods=['POST'])
def pause_game():
    """Toggle pause state"""
    game.pause_game()
    return jsonify(game.get_state())

@app.route('/api/restart', methods=['POST'])
def restart_game():
    """Restart the game"""
    game.reset()
    return jsonify(game.get_state())

@app.route('/api/move', methods=['POST'])
def move():
    """Handle snake movement and game step"""
    data = request.get_json()
    direction = data.get('direction')
    
    # Change direction if provided
    if direction and direction != "stop":
        game.change_direction(direction)
    
    # Execute game step (move snake, check collisions)
    game.step()
    
    return jsonify(game.get_state())

@app.route('/api/direction', methods=['POST'])
def change_direction():
    """Change snake direction without stepping"""
    data = request.get_json()
    direction = data.get('direction')
    
    if direction:
        game.change_direction(direction)
    
    return jsonify(game.get_state())

@app.route('/api/scores', methods=['GET', 'POST'])
def scores():
    """Handle high scores"""
    if request.method == 'POST':
        data = request.get_json()
        score = data.get('score', 0)
        # Update high score if current score is higher
        if score > game.scoreboard.high_score:
            game.scoreboard.high_score = score
        return ('', 204)
    
    return jsonify({
        "score": game.scoreboard.score,
        "high_score": game.scoreboard.high_score
    })

@app.route('/api/reset', methods=['POST'])
def reset_game():
    """Reset game to menu state"""
    game.__init__()  # Reinitialize game
    return jsonify(game.get_state())

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
