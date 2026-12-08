# Labyrinth

A small top-down maze game written in Python with [pygame-ce](https://pyga.me/).
You climb down through a hatch into a dark labyrinth and have to find the exit.
You only see a few tiles around you. Torches let you see further, and coins
are scattered along the paths.

## Features

- **3 levels.** Each one is bigger and darker than the last.
- **Darkness.** Only the tiles inside your circle of light are drawn.
- **Torches.** Every torch you pick up on a level adds one tile to your view range.
- **Coins.** Collect them along the way; your total is counted over all levels.
- **Info sidebar.** A panel on the right shows the current level and the
  coins and torches you collected.
- **Menu and victory screens.** Both are drawn by hand from pygame shapes.

## Requirements

- Python **3.12** or newer
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Installation and start

With uv:

```bash
git clone git@github.com:Jonmeu/Coil-Project202627.git
cd Coil-Project202627
uv sync
uv run labyrinth
```

With pip:

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e .
labyrinth                      # or: python -m labyrinth
```

## How to play

| Key                           | Action        |
|-------------------------------|---------------|
| Arrow keys or `W` `A` `S` `D` | Move one tile |
| Mouse                         | Menu buttons  |

Walk from the blue **start** tile to the purple **exit** tile. When you reach
the exit, the next level starts. After the last level you can play again from
the beginning.

### Debug keys (only with `DEV=true`)

| Key         | Action                              |
|-------------|-------------------------------------|
| `F10`       | Finish the current level            |
| `1` `2` `3` | Jump to level 1, 2 or 3             |
| `L`         | Turn the darkness (light) on or off |

## Configuration

Settings are read from a `.env` file in the project root:

```ini
DEV=false   # true enables the debug keys above
SPEED=7     # moves per second while an arrow key is held
```

## Levels

| Level | Size (tiles) | Base view range | Coins | Torches |
|-------|--------------|-----------------|-------|---------|
| 1     | 20 × 20      | 6               | 8     | 2       |
| 2     | 31 × 21      | 4               | 8     | 3       |
| 3     | 41 × 27      | 3               | 12    | 4       |

### Map format

Levels are plain text files in `src/labyrinth/map/lvlN/`. Every character is
one tile:

| Char | Meaning             |
|------|---------------------|
| `#`  | Wall (hedge)        |
| `-`  | Floor               |
| `S`  | Start of the player |
| `E`  | Exit                |
| `c`  | Coin                |
| `t`  | Torch               |

All rows must have the same length, and the outer border should be walls.

### Adding a new level

1. Create `src/labyrinth/map/lvl4/map4.txt` in the format above.
2. Add it to `LEVELS` in `src/labyrinth/map/levels.py`:

   ```python
   {"file": "lvl4/map4.txt", "view_range": 3},
   ```

The tile size is calculated automatically, so the map always fits next to the sidebar.

## Project structure

```
src/labyrinth/
├── __main__.py            # Entry point: window, game states and main loop
├── characters/
│   ├── player.py          # Player sprite, movement, collision, inventory
│   └── img/               # Player sprites (one per direction)
├── map/
│   ├── levels.py          # Level list (map file + view range)
│   ├── map_interpreter.py # Loads map files, finds tiles
│   └── lvl1/ lvl2/ lvl3/  # Map files
├── objects/
│   ├── object.py          # Base class for map objects
│   ├── object_enum.py     # Object names and colours
│   ├── item.py            # Collectable items (coin, torch)
│   ├── wall.py            # Wall tiles
│   └── img/               # Item images
└── screens/
    ├── ui.py              # Start and victory screens
    └── sidebar.py         # Info sidebar shown while playing
```

## Development

The dev tools are in the `dev` dependency group (installed by `uv sync`):

```bash
uv run ruff check src    # lint
uv run mypy src          # type check
uv run pytest            # tests
```

## License

[Apache License 2.0](LICENSE)
