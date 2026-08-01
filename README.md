# Tower of Hanoi CLI

## Overview

A command-line implementation of the classic Tower of Hanoi mathematical puzzle written in Python. The application features a text-based graphical interface, move tracking, and persistent score management.

## Project Structure

* `source_code.py`: Contains the core algorithmic logic and command-line rendering loop.


* `info.txt`: External text file containing the user manual and basic instructions.


* `score.txt`: Flat-file database used for persistent high-score tracking.



## Prerequisites

* Python 3.x installed on the host environment.
* All three project files located in the same working directory.

## Execution

Run the following command in your terminal:

```bash
python source_code.py

```

## Application Usage

### Main Menu

Upon execution, navigate the menu using the following exact inputs:

* **PLAY**: Initializes a new game session.


* **HIGHSCORE**: Accesses the persistent score ledger. Input **1** to purge the database or **EXIT** to return.


* **1**: Renders the game documentation from `info.txt`.


* **EXIT**: Terminates the application.



### Game Mechanics & Controls

* **Objective**: Transfer all 5 disks from peg **A** to peg **C** in ascending order.


* **Constraints**: A larger disk cannot be placed onto a smaller disk.


* **Input**: You must use strict uppercase characters (**A**, **B**, or **C**) to define source and destination pegs. Lowercase inputs are intentionally rejected.


* **Termination**: Enter **EXIT** during an active loop to abort the session and return to the main menu.
