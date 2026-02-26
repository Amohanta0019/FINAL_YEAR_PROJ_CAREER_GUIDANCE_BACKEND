import os
import seaborn as sns
import matplotlib.pyplot as plt

def plot_distributions(df, output_dir="reports/figures/distributions"):
    os.makedirs(output_dir, exist_ok=True)

    numeric_cols = df.select_dtypes(include="number").columns

    for col in numeric_cols:
        plt.figure(figsize=(6, 4))
        sns.histplot(df[col], kde=True)
        plt.title(f"Distribution of {col}")

        file_path = f"{output_dir}/{col}_distribution.png"
        plt.savefig(file_path, dpi=300, bbox_inches="tight")
        plt.close()

        print(f"[SAVED] {file_path}")

def plot_correlation(df, output_dir="reports/figures/correlations"):
    import os
    os.makedirs(output_dir, exist_ok=True)

    corr = df.select_dtypes(include="number").corr()

    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap="coolwarm")
    plt.title("Feature Correlation Matrix")

    plt.savefig(
        f"{output_dir}/correlation_heatmap.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()

def plot_career_means(df, output_dir="reports/figures/career_analysis"):
    import os
    os.makedirs(output_dir, exist_ok=True)

    career_means = df.groupby("career").mean(numeric_only=True)

    career_means.plot(kind="bar", figsize=(8, 5))
    plt.title("Average Marks by Career")
    plt.ylabel("Marks")

    plt.savefig(
        f"{output_dir}/career_means.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()

