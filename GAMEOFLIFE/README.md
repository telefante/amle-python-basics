# Game of Life: "AI-Mod"

A terminal version of [Conway's Game of Life](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life), written in plain Python with no dependencies. The board starts with the text **AI-Mod** drawn in block letters, then runs 50 generations so you can watch the letters break apart.

This is an exercise from the **AI Modelling** course (Week 1, Day 3: Python basics). It practises the basics covered that day:

- lists and nested lists (a 2D grid)
- `for` loops, `range` and `enumerate`
- `if`/`else` conditions
- functions that take and return values
- dictionaries (the `FONT` letter shapes)
- the modulo operator `%` (wrapping at the board edges)
- the standard library (`random`, `time`) and the `if __name__ == "__main__":` entry point

It also gives a first look at a core modelling idea: simple local rules, applied to every cell over and over, can produce complex behaviour across the whole board.

```
····································································
·················███··█████·······█···█···········█·················
················█···█···█·········██·██···········█·················
················█···█···█·········█·█·█··███···████·················
················█████···█···█████·█···█·█···█·█···█·················
················█···█···█·········█···█·█···█·█···█·················
················█···█···█·········█···█·█···█·█···█·················
················█···█·█████·······█···█··███···████·················
····································································
```

## Running it

You need Python 3.13 or newer. From this folder:

```bash
python main.py
```

or, with [uv](https://docs.astral.sh/uv/):

```bash
uv run main.py
```

1. The starting board is printed. Press **Enter** to start.
2. The screen redraws every 0.2 seconds for 50 generations, with the generation number below the board.
3. Press **Enter** again to exit.

The screen is cleared with ANSI escape codes, so use a terminal that supports them (macOS Terminal, iTerm2, most Linux terminals, Windows Terminal).

## The rules

Each cell is either alive (`█`) or dead (`·`). In every generation, each cell counts its 8 neighbours:

- A live cell with **2 or 3** live neighbours stays alive.
- A dead cell with **exactly 3** live neighbours comes to life.
- Every other cell dies or stays dead.

The board **wraps around** at the edges: the right edge touches the left edge and the top touches the bottom, so patterns that leave one side come back on the other.

## How the code works

Everything is in `main.py`. The board is a list of rows, and each row is a list of `0` (dead) and `1` (alive).

| Function | What it does |
|---|---|
| `create_empty_board()` | Returns a `HEIGHT` × `WIDTH` board of dead cells. |
| `create_random_board()` | Returns a board where each cell is randomly alive or dead. |
| `draw_text(board, text, top, left)` | Draws text onto the board using the `FONT` dictionary. Each letter is a 5×7 grid where `#` means alive. Spaces move 3 columns along; characters not in `FONT` are skipped. |
| `show_board(board)` | Prints the board, using `█` for live cells and `·` for dead ones. |
| `count_neighbors(board, y, x)` | Counts the live neighbours of one cell, wrapping at the edges with `%`. |
| `step(board)` | Applies the rules to every cell and returns the next generation as a new board. |
| `main()` | Centres "AI-Mod" on an empty board, shows it, then runs the 50-generation loop. |

## Things to try

- **Change the board size**: edit `WIDTH` and `HEIGHT` at the top of the file.
- **Start from random noise**: in `main()`, uncomment `board = create_random_board()` and remove the `create_empty_board()` and `draw_text(...)` lines.
- **Show different text**: change `text = "AI-Mod"`. Only `A`, `I`, `-`, `M`, `o` and `d` are defined, so add any other letters to `FONT` as 7 strings of 5 characters each. (The centring code in `main()` ignores characters that are not in `FONT`.)
- **Change the speed or length**: edit `time.sleep(0.2)` or `range(50)` in `main()`.

## Project layout

```
GAMEOFLIFE/
├── main.py          # the whole game
├── pyproject.toml   # project metadata (uv)
└── src/game/        # package scaffold created by `uv init`, not used by main.py
```

`pyproject.toml` defines a `game` command that points at `src/game`, not at `main.py`, so `uv run game` does not start this simulation. Use `python main.py` instead.


this odc was AI generateddddddsdssd ;) - maybe not ? 

