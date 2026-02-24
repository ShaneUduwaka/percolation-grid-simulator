# percolation-grid-simulator

A simple Python command-line program that simulates a percolation process using a randomly generated grid. The program can run with a default grid or custom dimensions.

## Features

* Generates random grid with empty slots
* Checks percolation status for each column
* Displays output in command prompt
* Saves output to text and HTML files
* Supports default grid (5x5) and custom sizes (3x3 to 9x9)

## How to Run

Run with default grid (5x5):

```
python perc.py
```

Run with custom grid size:

```
python perc.py 5x7
```

## Output

* Grid displayed in command prompt
* Results saved automatically to:

  * Text file (.txt)
  * HTML file (.html)
