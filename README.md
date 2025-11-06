# Program 7 – Temperature Conversion and Random Data Processing

A Python program that demonstrates random number generation, list processing, sublists, value-returning functions, and temperature conversion from Celsius to Fahrenheit.  
This project focuses on working with lists, sorting, and performing arithmetic and statistical operations.

---

## Description
The program generates a list of random Celsius temperatures and performs several calculations and transformations:
- Finds the **lowest and highest** temperatures.
- Checks for the presence and index of **0°C**.
- Creates a sorted **sublist of 10 random temperatures**.
- Converts that sublist to **Fahrenheit** using a value-returning function.
- Displays both Celsius and Fahrenheit values side by side in a formatted table.
- Calculates and displays the **average temperature** in both scales.

---

## Features
- Uses the `random` module to generate 50 random integer temperatures between -40°C and 40°C.
- Demonstrates list creation and comprehension.
- Creates a sublist of 10 random values using `random.choices()` and sorts it.
- Passes the sublist to a custom value-returning function `fah_equi()` that converts Celsius values to Fahrenheit.
- Displays results using formatted table output and average calculations.

---

## Core Logic
1. Generate a list of 50 random integers (`-40` to `40`) representing Celsius temperatures.  
2. Determine and print the lowest and highest temperatures.  
3. Check whether `0°C` is in the list and display its index if found.  
4. Create a sorted sublist of 10 random Celsius values.  
5. Pass the sublist to `fah_equi(sublistc)` to convert it to Fahrenheit equivalents.  
6. Display a table of Celsius and Fahrenheit temperatures.  
7. Compute and print the averages of both lists.  

---

## Functions
### `main()`
Handles data generation, sublist creation, table display, and average calculations.

### `fah_equi(sublistc)`
A value-returning function that:
- Uses the formula `F = (1.8 × C) + 32` for each Celsius value.  
- Returns a new list containing Fahrenheit equivalents.

---

## Input Validation
- All random values are integers within the specified range.  
- The program checks if `0°C` exists in the dataset and reports accordingly.  

---

## Build & Run

### Requirements
- Python 3.8 or newer  

### Execution
Run the program from a terminal or command prompt:
```bash
python program7.py
