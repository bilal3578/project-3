import csv
import matplotlib.pyplot as plt

def plot_runtime(filename="runtime_results.csv"):
    Ns = []
    experimental = []
    new_theoretical = []

    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            Ns.append(int(row["N"]))
            experimental.append(float(row["Experimental"]))
            new_theoretical.append(float(row["NewTheoretical"]))

    plt.figure(figsize=(10, 6))

    # Plot Experimental
    plt.plot(Ns, experimental, marker="o", label="Experimental")

    # Plot New Theoretical
    plt.plot(Ns, new_theoretical, marker="o", label="New Theoretical")

    plt.xlabel("Input size (N)")
    plt.ylabel("Time (seconds)")
    plt.title("Experimental vs New Theoretical Runtime")
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    plot_runtime()
