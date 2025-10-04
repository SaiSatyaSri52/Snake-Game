const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
let gameState = null;
let gameLoop = null;

const CANVAS_WIDTH = 600;
const CANVAS_HEIGHT = 600;
const CELL_SIZE = 20;

// Translate grid coordinates to canvas pixels
function toCanvasCoords(x, y) {
    return {
        cx: x + CANVAS_WIDTH / 2,
        cy: CANVAS_HEIGHT / 2 - y - CELL_SIZE
    };
}

async function fetchGame(url, options = {}) {
    const res = await fetch(url, options);
    return res.json();
}

async function newGame() {
    gameState = await fetchGame('/api/game');
    draw();
}

async function startGame() {
    gameState = await fetchGame('/api/start', { method: 'POST' });
    startGameLoop();
    draw();
}

async function pauseGame() {
    gameState = await fetchGame('/api/pause', { method: 'POST' });
    if (gameState.game_state === "paused") {
        stopGameLoop();
    } else {
        startGameLoop();
    }
    draw();
}

async function restartGame() {
    stopGameLoop();
    gameState = await fetchGame('/api/restart', { method: 'POST' });
    startGameLoop();
    draw();
}

async function sendMove(dir) {
    if (gameState.game_state !== "playing") return;

    gameState = await fetchGame('/api/move', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ direction: dir })
    });
    draw();
}

function startGameLoop() {
    if (gameLoop) clearInterval(gameLoop);
    gameLoop = setInterval(async() => {
        if (gameState.game_state === "playing") {
            gameState = await fetchGame('/api/move', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ direction: gameState.snake_direction || 'stop' })
            });
            draw();
        }
    }, 200); // Game moves every 200ms
}

function stopGameLoop() {
    if (gameLoop) {
        clearInterval(gameLoop);
        gameLoop = null;
    }
}

function draw() {
    if (!gameState) return;

    ctx.clearRect(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT);

    // Draw game based on state
    if (gameState.game_state === "menu") {
        drawMenu();
    } else if (gameState.game_state === "game_over") {
        drawGameOver();
    } else if (gameState.game_state === "paused") {
        drawGame();
        drawPauseOverlay();
    } else {
        drawGame();
    }
}

function drawGame() {
    // Draw food
    ctx.fillStyle = 'red';
    const f = toCanvasCoords(gameState.food.x, gameState.food.y);
    ctx.fillRect(f.cx, f.cy, CELL_SIZE, CELL_SIZE);

    // Draw snake
    ctx.fillStyle = 'lime';
    gameState.snake.forEach(seg => {
        const s = toCanvasCoords(seg.x, seg.y);
        ctx.fillRect(s.cx, s.cy, CELL_SIZE, CELL_SIZE);
    });

    // Draw score
    ctx.fillStyle = 'lime';
    ctx.font = '20px Courier';
    ctx.fillText(`Score: ${gameState.score}`, 10, 24);
    ctx.fillText(`High Score: ${gameState.high_score}`, 400, 24);
}

function drawMenu() {
    ctx.fillStyle = 'white';
    ctx.font = '48px Courier';
    ctx.textAlign = 'center';
    ctx.fillText('SNAKE GAME', CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2 - 100);

    ctx.font = '24px Courier';
    ctx.fillText('Press SPACE to Start', CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2 - 20);
    ctx.fillText('Use Arrow Keys to Move', CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2 + 20);
    ctx.fillText('Press P to Pause', CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2 + 60);

    ctx.textAlign = 'left';
}

function drawGameOver() {
    drawGame(); // Show final game state

    // Draw overlay
    ctx.fillStyle = 'rgba(0, 0, 0, 0.8)';
    ctx.fillRect(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT);

    ctx.fillStyle = 'red';
    ctx.font = '48px Courier';
    ctx.textAlign = 'center';
    ctx.fillText('GAME OVER', CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2 - 50);

    ctx.fillStyle = 'white';
    ctx.font = '24px Courier';
    ctx.fillText(`Final Score: ${gameState.score}`, CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2);
    ctx.fillText(`High Score: ${gameState.high_score}`, CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2 + 40);
    ctx.fillText('Press R to Restart', CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2 + 80);

    ctx.textAlign = 'left';
}

function drawPauseOverlay() {
    ctx.fillStyle = 'rgba(0, 0, 0, 0.6)';
    ctx.fillRect(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT);

    ctx.fillStyle = 'yellow';
    ctx.font = '48px Courier';
    ctx.textAlign = 'center';
    ctx.fillText('PAUSED', CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2);

    ctx.fillStyle = 'white';
    ctx.font = '24px Courier';
    ctx.fillText('Press P to Resume', CANVAS_WIDTH / 2, CANVAS_HEIGHT / 2 + 50);

    ctx.textAlign = 'left';
}

// Enhanced keyboard controls
document.addEventListener('keydown', e => {
    const key = e.key;

    // Game state controls
    if (key === ' ' && gameState.game_state === "menu") {
        startGame();
        return;
    }

    if (key.toLowerCase() === 'p' && (gameState.game_state === "playing" || gameState.game_state === "paused")) {
        pauseGame();
        return;
    }

    if (key.toLowerCase() === 'r' && gameState.game_state === "game_over") {
        restartGame();
        return;
    }

    // Movement controls
    const mapping = {
        ArrowUp: 'up',
        ArrowDown: 'down',
        ArrowLeft: 'left',
        ArrowRight: 'right'
    };

    if (mapping[key]) {
        sendMove(mapping[key]);
    }
});

// Initialize game
newGame();