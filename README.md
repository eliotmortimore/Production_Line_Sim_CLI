# Production Line Simulator - CLI

A command-line manufacturing simulation that models a three-stage production line process. This interactive simulator demonstrates how materials move through different manufacturing stages with random variations in production output.

## Features

- **Three-Stage Production Line**: Materials progress through Forming, CNC, and Buffing stations
- **Random Production Variations**: Each station has configurable min/max output ranges
- **ASCII Visualization**: Box-drawing characters display production queues
- **Interactive Controls**: Run, show, reset, and adjust settings through text commands
- **Settings Menu**: Adjust materials per turn and station output ranges

## How It Works

The simulation models a manufacturing process where:

1. **Materials Supply**: 30 raw materials are supplied per turn (configurable)
2. **Forming Station**: Processes materials with random output between 28-30 units
3. **CNC Station**: Processes formed parts with random output between 28-30 units
4. **Buffing Station**: Finishes CNC parts with random output between 28-29 units
5. **Completed Products**: Finished items are counted in the completed total

Each station has a queue where materials wait to be processed. The random variations simulate real-world factors that might affect production efficiency.

## Requirements

- Python 3.6+

## Getting Started

1. Clone this repository
2. Navigate to the project directory
3. Run the simulator:

```bash
python main.py
```

## Controls

- **Enter** or **run** (r): Advance the simulation by one turn
- **show** (s): Refresh the display without advancing
- **reset** (rs): Reset the simulation to initial state
- **settings** (st): Open settings to adjust parameters
- **quit** (q): Exit the simulator

## Customization

Through the settings menu you can adjust:

- **Materials per Turn**: Change how many raw materials are supplied each turn
- **Forming Station**: Adjust min/max production range
- **CNC Station**: Adjust min/max production range
- **Buffing Station**: Adjust min/max production range

## File Structure

```
cli/
├── main.py              # CLI interface and main loop
├── production_line.py   # Core simulation logic
├── variables.py         # Configuration and state variables
└── README.md            # This file
```

## Example Output

```
Turn: 5

Min/Max:
Forming : 28/29
CNC: 28/30
Buffing: 28/29

Materials supplied per turn: 30

┌────────────────────────────┐  ->  ┌────────────────────────────┐  ->  ┌────────────────────────────┐  ->  ┌────────────────────────────┐
│         Queue: 12          │  ->  │         Queue: 8           │  ->  │         Queue: 5           │  ->  │       Completed: 140       │
│          Forming           │  ->  │            CNC             │  ->  │          Buffing           │  ->  │         Completed          │
└────────────────────────────┘  ->  └────────────────────────────┘  ->  └────────────────────────────┘  ->  └────────────────────────────┘
```

## License

This project is open source and available under the MIT License.
