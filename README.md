# ⚔️ DSA Quest

Learn data structures and algorithms by fighting bosses in your terminal. You write Python functions; correct, fast solutions deal damage.

Inspired by [bashcrawl](https://github.com/bamr87/bashcrawl) and [WarriorJS](https://github.com/olistic/warriorjs).

## Quick start

Needs Python 3.9 or newer. No packages to install.

```bash
git clone https://github.com/YOUR_USERNAME/dsaquest.git
cd dsaquest
python game.py
```

## How to play

1. Read the floor's task and example.
2. Open `solution.py` (the game creates it), write your function and save.
3. Type a command in the game:

| Command | What it does |
|---|---|
| `test` | Tries one small example. No XP at stake. |
| `fight` | Runs random tests. Pass them all to win. |
| `hint` | Shows a free hint. |
| `quit` | Leaves the game. |

## XP and failure

There is no death. You never lose skills or cleared floors.

| Result | Trial | Boss |
|---|---|---|
| Win | +50 XP | +150 XP |
| Wrong or too slow | -5 XP | -20 XP |
| Crash, typo or no return value | No loss | No loss |

XP never drops below zero.

## Main quest

| Rank | Topic | Boss |
|---|---|---|
| F | Arrays | Goblin Twins |
| E | Stacks | Bracket Golem |
| D | Hash maps | Mimic Pair |
| C | Binary search | Echo Hydra |
| B | Sorting and intervals | Overlap Wraith |
| A | Breadth-first search | Maze Minotaur |
| S | Dynamic programming | Coin Dragon |

## Practice worlds

| World | Floors | Command |
|---|---|---|
| Basic Maths | 14 | `python maths.py` |
| Arrays | 4 | `python worlds.py arrays` |
| Hashing | 4 | `python worlds.py hashing` |
| Strings | 8 | `python worlds.py strings` |
| Recursion | 10 | `python worlds.py recursion` |
| Sorting | 8 | `python worlds.py sorting` |

Each world keeps its own save and XP. All of them share `solution.py`.

## Project layout

| File | Purpose |
|---|---|
| `game.py` | Game engine |
| `levels.py` | Main quest floors |
| `lessons.py` | Lessons and examples |
| `maths.py` | Basic Maths world |
| `worlds.py` | Other practice worlds |

## Reset progress

Delete `save.json` (main quest) or the matching `save_*.json` file.

## Limitations

- Your code runs directly on your computer, with no sandbox. Don't run solutions you haven't read.
- The speed limit counts lines of your code, so built-ins can get around it.

## Roadmap

- [ ] Linked lists
- [ ] Stacks and queues world
- [ ] Binary search world
- [ ] Trees, heaps and graphs
- [ ] More dynamic programming
