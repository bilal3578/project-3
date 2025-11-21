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

    results = []

    # 1. Run experimental measurements
    for n in sizes:
        boxes = generate_random_boxes(n)

        start = time.perf_counter()
        max_stack_height(boxes)
        end = time.perf_counter()

        runtime = end - start
        print(f"N = {n} → time = {runtime:.6f} seconds")

        results.append({"N": n, "Experimental": runtime})

    # 2. Add theoretical column (n^2)
    for item in results:
        item["Theoretical"] = item["N"] ** 2

    # 3. Compute scaling factor
    sum_exp = sum(item["Experimental"] for item in results)
    sum_theo = sum(item["Theoretical"] for item in results)
    scaling_factor = sum_exp / sum_theo

    print(f"\nScaling factor (c) = {scaling_factor}")

    # 4. Compute New Theoretical = c * n^2
    for item in results:
        item["ScalingFactor"] = scaling_factor
        item["NewTheoretical"] = item["Theoretical"] * scaling_factor

    # 5. Save to CSV
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            ["N", "Experimental", "Theoretical", "ScalingFactor", "NewTheoretical"]
        )
        for item in results:
            writer.writerow([
                item["N"],
                item["Experimental"],
                item["Theoretical"],
                item["ScalingFactor"],
                item["NewTheoretical"]
            ])

    print(f"\nSaved detailed results to {filename}")
    return results


if __name__ == "__main__":
    sizes = [
        10, 50, 100, 200, 500, 800, 1000, 1500, 2000,
        3000, 4000, 5000, 6000, 7000, 8000,
        9000, 10000, 12500, 15000, 17500
    ]
    run_experiment(sizes)
