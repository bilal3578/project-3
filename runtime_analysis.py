import random
import time
import csv
from box_stacking import max_stack_height


def generate_random_boxes(n):
    # Generate n random boxes (h, w, d)
    boxes = []
    for _ in range(n):
        h = random.uniform(1, 50)
        w = random.uniform(1, 50)
        d = random.uniform(1, 50)
        boxes.append((h, w, d))
    return boxes


def run_experiment(sizes, filename="runtime_results.csv"):
    
    # Run runtime experiment for different N values and save to CSV
    
    results = []

    for n in sizes:
        boxes = generate_random_boxes(n)

        start = time.perf_counter()
        max_stack_height(boxes)
        end = time.perf_counter()

        runtime = end - start
        print(f"N = {n} → time = {runtime:.6f} seconds")

        results.append((n, runtime))

    # Save to CSV
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["N", "Runtime"])
        writer.writerows(results)

    print(f"\nSaved results to {filename}")
    return results


if __name__ == "__main__":
    sizes = [10, 50, 100, 500, 1000]   # can be adjusted for different values of N
    run_experiment(sizes)