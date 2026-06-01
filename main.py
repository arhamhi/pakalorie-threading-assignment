from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
import threading
import time


@dataclass(frozen=True)
class FoodScan:
    """One food item selected from the Pakalorie scan/result flow."""

    image_id: str
    predicted_food: str
    servings: float


@dataclass(frozen=True)
class NutritionResult:
    image_id: str
    food_name: str
    thread_name: str
    calories: int
    protein: int
    carbs: int
    fat: int


FOOD_DATABASE = {
    "chicken biryani": {"calories": 520, "protein": 25, "carbs": 58, "fat": 18},
    "nihari": {"calories": 560, "protein": 30, "carbs": 18, "fat": 42},
    "daal chawal": {"calories": 430, "protein": 16, "carbs": 70, "fat": 9},
    "aloo paratha": {"calories": 340, "protein": 8, "carbs": 46, "fat": 14},
    "chicken karahi": {"calories": 480, "protein": 36, "carbs": 10, "fat": 32},
    "seekh kabab": {"calories": 290, "protein": 22, "carbs": 8, "fat": 19},
}


SAMPLE_SCANS = [
    FoodScan(image_id="IMG-101", predicted_food="chicken biryani", servings=1.0),
    FoodScan(image_id="IMG-102", predicted_food="nihari", servings=0.75),
    FoodScan(image_id="IMG-103", predicted_food="daal chawal", servings=1.25),
    FoodScan(image_id="IMG-104", predicted_food="aloo paratha", servings=1.0),
    FoodScan(image_id="IMG-105", predicted_food="chicken karahi", servings=0.8),
    FoodScan(image_id="IMG-106", predicted_food="seekh kabab", servings=1.5),
]


def estimate_nutrition(scan: FoodScan) -> NutritionResult:
    """
    Worker function executed by each thread.

    In the real Pakalorie app, this step would combine image-recognition output
    with food nutrition lookup. The short sleep simulates API/database latency,
    which is the kind of work that benefits from Python threads.
    """

    thread_name = threading.current_thread().name
    base = FOOD_DATABASE[scan.predicted_food]

    time.sleep(0.8)

    return NutritionResult(
        image_id=scan.image_id,
        food_name=scan.predicted_food.title(),
        thread_name=thread_name,
        calories=round(base["calories"] * scan.servings),
        protein=round(base["protein"] * scan.servings),
        carbs=round(base["carbs"] * scan.servings),
        fat=round(base["fat"] * scan.servings),
    )


def run_sequential(scans: list[FoodScan]) -> tuple[list[NutritionResult], float]:
    start = time.perf_counter()
    results = [estimate_nutrition(scan) for scan in scans]
    return results, time.perf_counter() - start


def run_parallel(scans: list[FoodScan], max_workers: int = 4) -> tuple[list[NutritionResult], float]:
    start = time.perf_counter()
    results: list[NutritionResult] = []

    with ThreadPoolExecutor(max_workers=max_workers, thread_name_prefix="PakalorieWorker") as executor:
        future_to_scan = {executor.submit(estimate_nutrition, scan): scan for scan in scans}

        for future in as_completed(future_to_scan):
            results.append(future.result())

    results.sort(key=lambda item: item.image_id)
    return results, time.perf_counter() - start


def print_results(results: list[NutritionResult]) -> None:
    print("Parallel nutrition analysis results")
    print("-" * 72)
    for item in results:
        print(
            f"{item.image_id} | {item.thread_name:<18} | {item.food_name:<16} | "
            f"{item.calories:>4} kcal | P:{item.protein:>2}g C:{item.carbs:>2}g F:{item.fat:>2}g"
        )

    totals = {
        "calories": sum(item.calories for item in results),
        "protein": sum(item.protein for item in results),
        "carbs": sum(item.carbs for item in results),
        "fat": sum(item.fat for item in results),
    }

    print("-" * 72)
    print(
        "Combined meal total: "
        f"{totals['calories']} kcal, "
        f"Protein {totals['protein']}g, "
        f"Carbs {totals['carbs']}g, "
        f"Fat {totals['fat']}g"
    )


def main() -> None:
    print("Pakalorie batch scan processor")
    print(f"Food scans queued: {len(SAMPLE_SCANS)}")
    print()

    _, sequential_time = run_sequential(SAMPLE_SCANS)
    parallel_results, parallel_time = run_parallel(SAMPLE_SCANS)
    speedup = sequential_time / parallel_time if parallel_time else 0

    print_results(parallel_results)
    print()
    print(f"Sequential processing time: {sequential_time:.2f} seconds")
    print(f"Parallel processing time:   {parallel_time:.2f} seconds")
    print(f"Speed improvement:          {speedup:.2f}x faster")


if __name__ == "__main__":
    main()
