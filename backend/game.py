import random

# Game constants
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20

class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.segments = [(0, 0), (-CELL_SIZE, 0), (-2*CELL_SIZE, 0)]
        self.direction = "stop"

    def move(self):
        if self.direction == "stop":
            return
            
        x, y = self.segments[0]
        if self.direction == "up":
            y += CELL_SIZE
        elif self.direction == "down":
            y -= CELL_SIZE
        elif self.direction == "left":
            x -= CELL_SIZE
        elif self.direction == "right":
            x += CELL_SIZE
        new_head = (x, y)
        self.segments = [new_head] + self.segments[:-1]

    def grow(self):
        self.segments.append(self.segments[-1])

    def change_direction(self, new_direction):
        opposite = {"up": "down", "down": "up", "left": "right", "right": "left"}
        # Prevent moving into opposite direction (snake can't reverse into itself)
        if new_direction != opposite.get(self.direction) and new_direction != "stop":
            self.direction = new_direction

    def check_self_collision(self):
        return self.segments[0] in self.segments[1:]

    def check_wall_collision(self):
        x, y = self.segments[0]
        half_w, half_h = WIDTH/2, HEIGHT/2
        return not (-half_w < x < half_w and -half_h < y < half_h)

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.refresh()

    def refresh(self):
        max_x = WIDTH//2 - CELL_SIZE
        max_y = HEIGHT//2 - CELL_SIZE
        x = random.randrange(-max_x, max_x+1, CELL_SIZE)
        y = random.randrange(-max_y, max_y+1, CELL_SIZE)
        self.position = (x, y)

class Scoreboard:
    def __init__(self):
        self.score = 0
        self.high_score = 0

    def increase(self):
        self.score += 1
        if self.score > self.high_score:
            self.high_score = self.score

    def reset(self):
        self.score = 0

class SnakeGame:
    def __init__(self):
        self.snake = Snake()
        self.food = Food()
        self.scoreboard = Scoreboard()
        self.game_state = "menu"  # "menu", "playing", "paused", "game_over"
        self.game_over = False

    def reset(self):
        """Reset game to initial state"""
        self.snake.reset()
        self.food.refresh()
        self.scoreboard.reset()
        self.game_state = "playing"
        self.game_over = False

    def start_game(self):
        """Start the game from menu"""
        if self.game_state == "menu":
            self.reset()
        self.game_state = "playing"

    def pause_game(self):
        """Toggle pause state"""
        if self.game_state == "playing":
            self.game_state = "paused"
        elif self.game_state == "paused":
            self.game_state = "playing"

    def change_direction(self, direction):
        """Change snake direction"""
        if self.game_state == "playing":
            self.snake.change_direction(direction)

    def step(self):
        """Execute one game step (move snake, check collisions, etc.)"""
        if self.game_state != "playing":
            return

        # Move snake
        self.snake.move()

        # Check food collision
        if self.snake.segments[0] == self.food.position:
            self.snake.grow()
            self.food.refresh()
            self.scoreboard.increase()

        # Check collisions (walls or self)
        if self.snake.check_wall_collision() or self.snake.check_self_collision():
            self.game_state = "game_over"
            self.game_over = True

    def get_state(self):
        """Get current game state as dictionary"""
        return {
            "snake": [{"x": x, "y": y} for x, y in self.snake.segments],
            "food": {"x": self.food.position[0], "y": self.food.position[1]},
            "score": self.scoreboard.score,
            "high_score": self.scoreboard.high_score,
            "game_state": self.game_state,
            "game_over": self.game_over,
            "snake_direction": self.snake.direction
        }
