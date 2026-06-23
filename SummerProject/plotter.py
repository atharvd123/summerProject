import matplotlib.pyplot as plt
import numpy as np

# Plots the data of the metrics
def dataPlotter(name, maxBin, binSize, data1, data2, data3):
    Japanese = data1
    Korean = data2
    MangolMir = data3

    data = [np.array(Japanese), np.array(Korean), np.array(MangolMir)]

    labels = ["Japanese", "Korean", "Mangol Mir"]
    colors = ["#eba636", "#d1495b", "#00798c"]
    bins = np.arange(0, maxBin + binSize, binSize)

    fig, ax = plt.subplots(figsize=(10, 6))

    # Makes the frequencies scores from 0 to 1
    weights = [np.ones_like(d) / len(d) for d in data]

    ax.hist(data, bins=bins, weights=weights, label=labels, color=colors)

    # Formatting
    ax.set_title(name, fontsize=14, fontweight='bold')
    ax.set_xlabel(name + " Values", fontsize=12)
    ax.set_ylabel("Frequency", fontsize=12)

    ax.set_xticks(np.arange(0, maxBin + binSize, binSize))  
    ax.legend(fontsize=11)
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.set_ylim(bottom=0)
    ax.set_xlim(left=0, right=maxBin)

    plt.tight_layout()
    print("Saving as " + name + ".png")
    plt.savefig(fname=("Data/" + name + ".png"))
    plt.close(fig)