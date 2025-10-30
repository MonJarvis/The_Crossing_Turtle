# Turtle Crossing Game 🐢🚗

A fun and challenging game where you help a turtle cross a busy road! Avoid the cars and reach the other side to level up.

## Game Description

Guide your turtle safely across the road while dodging colorful cars moving at different speeds. The game gets progressively harder as you advance through levels - the cars move faster, and you need quick reflexes to survive!

## How to Play

### Controls
- **Up Arrow (↑)**: Move turtle forward
- **Down Arrow (↓)**: Move turtle backward

### Objective
- Start at the bottom of the screen
- Navigate through traffic to reach the top
- Each successful crossing increases your level
- Avoid colliding with any cars!
- The game gets faster with each level

### Game Over
The game ends when your turtle collides with a car. Your final level will be displayed on screen.

## Installation Instructions

### Running from Source Code

#### Requirements:
- Python 3.6 or higher
- Turtle graphics library (comes with Python)

#### Steps:
1. Clone or download this repository
2. Navigate to the Turtle_Crossing directory
3. Run the game:
   ```bash
   python3 main.py
   ```

## Features

- 🎨 Colorful cars with random colors (red, blue, green, yellow, purple, orange)
- 📈 Progressive difficulty - cars speed up with each level
- 🎮 Simple and intuitive controls
- 💯 Level tracking with on-screen scoreboard
- 🎯 Collision detection

## Game Mechanics

- Cars spawn randomly on the right side and move left
- Each car has a different speed
- More cars appear as the game progresses
- Game speed increases with each level
- Player starts at the bottom and must reach the top

## System Requirements

- **Operating System**: Windows, macOS, or Linux
- **Python Version**: 3.6 or higher
- **Memory**: 128MB RAM or more
- **Display**: Any display capable of 600x600 resolution

## File Structure

```
Turtle_Crossing/
├── main.py          # Main game loop
├── player.py        # Player (turtle) class
├── car.py          # Car class with movement logic
├── score.py        # Scoreboard class
└── README.md       # This file
```

## Tips for Playing

1. **Timing is key** - Watch the car patterns before crossing
2. **Stay calm** - The game gets faster but panic leads to mistakes
3. **Use both directions** - Sometimes moving backward saves your life
4. **Focus on gaps** - Look for spaces between cars to move through
5. **Practice makes perfect** - Learn the car speeds and patterns

## Troubleshooting

**Game won't start:**
- Ensure Python 3.6+ is installed
- Make sure all files (main.py, player.py, car.py, score.py) are in the same directory

**Controls not working:**
- Click on the game window to ensure it has focus
- Check that no other application is intercepting key presses

**Game runs too fast/slow:**
- The speed automatically adjusts with each level
- You can modify the `time.sleep()` value in main.py for custom speed

## Credits

Created by MonJarvis using Python's Turtle graphics library.

## License

This project is open source and available for educational purposes.

## Future Enhancements

Ideas for future versions:
- High score tracking
- Power-ups (speed boost, invincibility)
- Different difficulty modes
- Sound effects
- Multiple lanes with varying traffic density
- Obstacles besides cars

---

Have fun and try to beat your high score! 🎮🏆