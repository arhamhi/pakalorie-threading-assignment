# Pakalorie Threading Assignment

This is a small Parallel and Distributed Computing task linked to my FYP, Pakalorie.

Pakalorie is a food recognition and calorie tracking app. For this assignment, I added a batch nutrition processor that handles multiple food scan results using Python threads.

## What I Added

The program takes sample food scan results, like biryani, nihari, daal chawal, and karahi, then sends them to worker threads. Each thread calculates the calories and macros for one item.

The code uses:

- `ThreadPoolExecutor`
- `estimate_nutrition()` as the worker function
- multiple food scan inputs
- a comparison between normal sequential processing and threaded processing

## Flow

1. A user scans or selects more than one food item.
2. The app receives those food names as scan results.
3. Each food item goes to a separate worker thread.
4. The threads calculate nutrition values at the same time.
5. The program prints each result and the combined meal total.

## How To Run

```bash
python main.py
```

## Output

The output prints the worker thread used for each food item, the estimated calories, protein, carbs, and fat. It also prints the sequential time, parallel time, and the speed improvement.

## Files

- `main.py`: threading logic and sample Pakalorie food data
- `README.md`: short explanation of the feature and flow
