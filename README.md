# Project 3:  Box Stacking

This project implements a **Box Stacking algorithm**, performs **runtime
analysis** over varying input sizes, and generates **runtime plots**
using Matplotlib.

## Project Structure

    project-3/
    │
    ├── .gitignore
    ├── box_stacking.py          # Core algorithm implementation
    ├── test_box_stacking.py     # Unit tests for the algorithm
    ├── runtime_analysis.py      # Measures runtime over increasing input sizes
    ├── plot_runtime.py          # Generates runtime plot from CSV
    ├── runtime_results.csv      # Saved runtime data (generated)

## How to Run the Project

### 1. Install Dependencies

Ensure you have **Python 3.8+** installed.

Install required libraries:

    pip install matplotlib pandas

## 2. Run Unit Tests

    python test_box_stacking.py

##  3. Generate Runtime Data

    python runtime_analysis.py

This will generate or update:

    runtime_results.csv

## 4. Plot the Runtime Graph 

    python plot_runtime.py

A Matplotlib graph window will appear with the runtime plot.

## Notes

-   Modify input sizes inside `runtime_analysis.py` as needed.
-   The project is modular --- feel free to extend it.
