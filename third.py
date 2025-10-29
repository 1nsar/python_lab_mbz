import random

import matplotlib.pyplot as plt


def main():
    random.seed(42)

    products = ["Alpha", "Beta", "Gamma", "Delta"]
    quarterly_sales = [random.randint(80, 160) for _ in products]

    indices = list(range(len(products)))
    bar_width = 0.6
    colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2"]

    plt.figure(figsize=(8, 5))
    plt.bar(indices, quarterly_sales, width=bar_width, color=colors, edgecolor="black")
    plt.xticks(indices, products)
    plt.title("Simulated Quarterly Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Sales (units)")
    plt.ylim(0, max(quarterly_sales) + 20)
    plt.grid(axis="y", alpha=0.3, linestyle="--")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
