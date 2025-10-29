import pandas as pd
import matplotlib.pyplot as plt


def main():
    df = pd.read_csv("weather.csv")
    subset = df[["temp_max", "wind"]].dropna()

    pearson_corr = subset["temp_max"].corr(subset["wind"])
    print(f"Pearson correlation (temp_max vs wind): {pearson_corr:.3f}")

    plt.figure(figsize=(8, 5))
    plt.scatter(subset["temp_max"], subset["wind"], alpha=0.6, label="Daily values")
    plt.title("Correlation between Daily Maximum Temperature and Wind Speed")
    plt.xlabel("Daily maximum temperature")
    plt.ylabel("Wind speed")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
