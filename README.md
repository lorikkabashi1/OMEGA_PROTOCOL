
# OMEGA PROTOCOL
### Autonomous AI Survival in an Unknown Alien Megastructure

OMEGA PROTOCOL is a Python-based autonomous multi-robot
survival simulation in an unknown alien environment.

## Main Algorithms
- Dijkstra
- A* Search
- Greedy Task Allocation
- Reservation-Based Multi-Robot Coordination
- 0/1 Knapsack using Dynamic Programming
- Minimax
- Alpha-Beta Pruning

## Features
- Partially observable environment
- Multiple autonomous robot roles
- Dynamic environmental events
- Hostile AI with Patrol, Chase and Attack
- Pygame visualization
- Automated unit tests

## Installation

```bash
python -m venv .venv
```

Windows:
```powershell
.venv\Scripts\activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Controls
- 1, 2, 3: Select robot
- A, B, C, D, E, F: Move robot
- M: Minimax decision
- ESC: Exit simulation

## Technologies
- Python
- Pygame
- Matplotlib
