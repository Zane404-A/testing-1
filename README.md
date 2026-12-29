# Parking Fee Calculation System

A Python script that calculates parking fees in KHR based on vehicle type (`Motorcycle`, `Car`, or `Tuktuk`) and parking duration in minutes, then prints a formatted parking receipt.

## Features
* Loop-based input validation that re-prompts until a valid vehicle type (`Motorcycle`, `Car`, or `Tuktuk`) and non-negative parking duration are entered
* Tiered pricing rates (up to 1 hour, 2 hours, 3 hours, 4 hours, and extra hours)
* Automatic rounding up for extra hours past 4 hours (240 minutes)
* Formatted receipt output in KHR

## Built With
* Python
* VS Code

## How to Run
python "Parking Fee Calculation System.py"
