# 🎮 Flappy Bird Games

Two Python implementations of the classic Flappy Bird game - a simple version and a Halloween-themed version with enhanced features!

Repository: [https://github.com/james-k-klarna/flappybird](https://github.com/james-k-klarna/flappybird)

---

## 🎯 Games Included

### 1. Simple Flappy Bird (`simple_flappy.py`)
A clean, functional implementation focused on core gameplay mechanics. Perfect for learning and understanding the game mechanics.

**Features:**
- ✅ Simple, clean graphics (functional over fancy)
- ✅ BitmapFont rendering (no external font dependencies)
- ✅ Auto-restart after collision
- ✅ Score tracking with high score
- ✅ Multiple keyboard controls (SPACE, UP, W, ENTER)
- ✅ Smooth gravity-based physics

### 2. Halloween Flappy Witch (`halloween_flappy.py`)
A spooky Halloween-themed version with enhanced graphics and gameplay features!

**Features:**
- 🧙 Witch character riding a broomstick with animated hat
- 🎃 Pumpkin pipes with glowing eyes
- 🌙 Night sky with twinkling stars and animated moon
- 🎚️ **4 Difficulty Levels** (Easy, Medium, Hard, Nightmare)
- 🎨 Enhanced Halloween-themed graphics
- ✨ Magic sparkles and atmospheric effects
- 📊 Level indicator and enhanced UI

---

## 🐍 Python Compatibility

Both games are **fully compatible** with:
- ✅ **Python 3.9.6+** (tested with 3.9.24)
- ✅ **Python 3.11.x** (tested with 3.11.13)
- ✅ **Python 3.13.x** (tested with 3.13.8)

The games include built-in version checking and will display an error message if your Python version is too old.

### Dependencies

**Required:**
- `pygame` (install with: `pip install pygame`)

**Standard Library Only:**
- `random`
- `sys`
- `math`

No external font dependencies - both games use custom BitmapFont rendering!

---

## 🚀 Getting Started

### Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com/james-k-klarna/flappybird.git
   cd flappybird/Mini-Python-Projects/Flappy\ Bird\ Game
   ```

2. **Install pygame:**
   ```bash
   pip install pygame
   ```
   
   Or use a virtual environment (recommended):
   ```bash
   python3 -m venv flappy_env
   source flappy_env/bin/activate  # On Windows: flappy_env\Scripts\activate
   pip install pygame
   ```

3. **Run the games:**
   ```bash
   # Simple version
   python simple_flappy.py
   
   # Halloween version
   python halloween_flappy.py
   ```

### Controls

**Simple Flappy Bird:**
- `SPACE`, `UP`, `W`, or `ENTER` - Jump/Fly
- `ESCAPE` - Quit game
- Auto-restarts after collision

**Halloween Flappy Witch:**
- `SPACE`, `UP`, `W`, or `ENTER` - Fly
- `1` - Easy difficulty
- `2` - Medium difficulty  
- `3` - Hard difficulty
- `4` - Nightmare difficulty
- `ESCAPE` - Quit game
- Auto-restarts after collision

---

## 📋 Game Details

### Simple Flappy Bird

A minimalist approach to the classic Flappy Bird formula. Focuses on clean code and core gameplay mechanics.

**Gameplay:**
- Navigate through green pipe obstacles
- Score points by passing through pipes
- Game auto-restarts after collision
- High score tracking

**Technical Highlights:**
- Custom BitmapFont for text rendering
- No external font dependencies
- Clean, readable code structure
- Optimized collision detection

### Halloween Flappy Witch

A feature-rich Halloween-themed version with multiple difficulty levels and enhanced visuals.

**Gameplay:**
- Fly through pumpkin obstacles
- 4 difficulty levels affect:
  - Gravity strength
  - Jump power
  - Pipe speed
  - Gap size
  - Pipe spacing
- Dynamic difficulty adjustment
- Atmospheric Halloween environment

**Technical Highlights:**
- Animated witch character with broom and hat
- Glowing pumpkin eyes with animation
- Star field and moon phases
- Difficulty system with multiple parameters
- Enhanced visual effects

---

## 💡 Future Update Ideas

### Simple Flappy Bird Enhancements

**Gameplay:**
- [ ] Power-ups (slow motion, shield, double points)
- [ ] Obstacle variety (moving pipes, rotating hazards)
- [ ] Special pipes that give bonus points
- [ ] Combo system for consecutive successful passes
- [ ] Endless mode with increasing difficulty

**Visual:**
- [ ] Particle effects on collision
- [ ] Smooth bird rotation animation
- [ ] Background parallax scrolling
- [ ] Day/night cycle
- [ ] Weather effects (rain, fog)

**Features:**
- [ ] Save high scores to file
- [ ] Achievements system
- [ ] Sound effects
- [ ] Music tracks
- [ ] Pause functionality
- [ ] Statistics tracking (best streak, total distance)

**Technical:**
- [ ] Configuration file for game settings
- [ ] Replay system
- [ ] Performance metrics display
- [ ] Mobile touch controls support

### Halloween Flappy Witch Enhancements

**Gameplay:**
- [ ] Seasonal obstacles (ghosts, bats, spiders)
- [ ] Trick-or-treat mechanics (collect candy for bonuses)
- [ ] Boss encounters (flying monsters)
- [ ] Potion system (temporary power-ups)
- [ ] Spell casting (special abilities)

**Visual:**
- [ ] More Halloween creatures (bats, cats, ravens)
- [ ] Cauldron obstacles with smoke effects
- [ ] Animated cobwebs between pipes
- [ ] Haunted house backgrounds
- [ ] Lightning effects during storms
- [ ] Witch's familiar (pet cat) that follows

**Features:**
- [ ] Costume system (different witch outfits)
- [ ] Different broom types with varying speeds
- [ ] Halloween-themed achievements
- [ ] Leaderboard system
- [ ] Time attack mode
- [ ] Survival mode (survive as long as possible)

**Atmosphere:**
- [ ] Dynamic weather (fog, rain, thunder)
- [ ] Variable moon phases affecting visibility
- [ ] Haunted sound effects and ambient music
- [ ] Spooky voiceovers
- [ ] Jump scare moments (rare)

**Technical:**
- [ ] Save system for progress and costumes
- [ ] Daily challenges
- [ ] Seasonal events (special Halloween modes)
- [ ] Multiplayer race mode
- [ ] Replay recording and sharing

---

## 🛠️ Development

### Project Structure
```
Flappy Bird Game/
├── simple_flappy.py      # Simple version
├── halloween_flappy.py   # Halloween version
├── README.md             # This file
└── flappy_env/          # Virtual environment (optional)
```

### Code Features

**BitmapFont System:**
Both games use a custom pixel font renderer that draws characters using pygame primitives. This eliminates the need for external font files and ensures consistent rendering across all systems.

**Physics System:**
- Gravity-based movement
- Velocity-based rotation
- Smooth collision detection
- Boundary handling

**Game State Management:**
- Clean state transitions
- Auto-restart functionality
- Score persistence during session
- Difficulty level management

---

## 📝 License

This project is open source and available for educational purposes.

---

## 🤝 Contributing

Feel free to fork, modify, and enhance these games! Some ideas:
- Add new game modes
- Improve graphics and animations
- Add sound effects and music
- Implement new features from the update ideas list
- Optimize performance
- Add more difficulty levels

---

## 🙏 Acknowledgments

- Inspired by the classic Flappy Bird game
- Built with Python and Pygame
- Tested across multiple Python versions (3.9, 3.11, 3.13)

---

**Enjoy playing! 🎮🎃**
