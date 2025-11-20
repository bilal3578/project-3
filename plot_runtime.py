import csv
import matplotlib.pyplot as plt

def plot_runtime(filename="runtime_results.csv"):
    Ns = []
    times = []

    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            Ns.append(int(row["N"]))
            times.append(float(row["Runtime"]))

    plt.figure(figsize=(8, 6))
    plt.plot(Ns, times, marker="o")
    plt.xlabel("Number of box types (N)")
    plt.ylabel("Runtime (seconds)")
    plt.title("Runtime of Box Stacking Algorithm vs Input Size")
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    plot_runtime()