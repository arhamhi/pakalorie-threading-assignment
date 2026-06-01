# Pakalorie Threading Assignment

This repository contains a small Final Year Project feature demo for the Parallel and Distributed Computing assignment.

Added feature: multithreaded batch nutrition analysis for Pakalorie food scan results.

## What It Does

Pakalorie is an AI-powered Pakistani food recognition and calorie tracking app. This assignment demo takes multiple food scan results and processes their nutrition estimates in parallel using Python threads.

The main implementation uses:

- `ThreadPoolExecutor`
- A worker function named `estimate_nutrition`
- Multiple sample Pakalorie food scan items
- Sequential vs parallel execution time comparison

## Navigation Flow

1. User scans or selects multiple food items in Pakalorie.
2. Each food item is placed into a batch processing queue.
3. Each item is assigned to a worker thread.
4. Threads calculate nutrition values in parallel.
5. The final combined calorie and macro result is printed.

## How To Run

```bash
python main.py
```

## Expected Output

The terminal output shows:

- Multiple Pakalorie food scan results
- Worker thread names
- Calories and macro values
- Combined meal total
- Sequential processing time
- Parallel processing time
- Speed improvement

## Files

- `main.py` - main multithreading implementation
- `README.md` - assignment description and navigation flow
