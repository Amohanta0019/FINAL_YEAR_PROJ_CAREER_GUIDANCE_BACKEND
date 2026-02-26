import pandas as pd


class DataMerger:
    """
    Merges real and synthetic datasets by
    aligning schemas and removing unmatched columns.
    """

    def __init__(self, real_path: str, synthetic_path: str):
        self.real_path = real_path
        self.synthetic_path = synthetic_path

    def load_data(self):
        real_df = pd.read_csv(self.real_path)
        synthetic_df = pd.read_csv(self.synthetic_path)
        return real_df, synthetic_df

    def align_schema(self, real_df, synthetic_df):
        """
        Keeps only common columns.
        Synthetic data schema is treated as reference.
        """

        common_cols = list(
            set(real_df.columns).intersection(set(synthetic_df.columns))
        )

        # Safety check
        if "career" not in common_cols:
            raise ValueError("Target column 'career' missing after alignment.")

        dropped_real = set(real_df.columns) - set(common_cols)
        dropped_synth = set(synthetic_df.columns) - set(common_cols)

        if dropped_real:
            print(f"[INFO] Dropped from real data: {dropped_real}")
        if dropped_synth:
            print(f"[INFO] Dropped from synthetic data: {dropped_synth}")

        return real_df[common_cols], synthetic_df[common_cols]

    def add_source_column(self, real_df, synthetic_df):
        real_df = real_df.copy()
        synthetic_df = synthetic_df.copy()

        real_df["data_source"] = "real"
        synthetic_df["data_source"] = "synthetic"

        return real_df, synthetic_df

    def merge(self):
        real_df, synthetic_df = self.load_data()
        real_df, synthetic_df = self.align_schema(real_df, synthetic_df)
        real_df, synthetic_df = self.add_source_column(real_df, synthetic_df)

        merged_df = pd.concat(
            [real_df, synthetic_df],
            ignore_index=True
        )

        merged_df = merged_df.sample(
            frac=1,
            random_state=42
        ).reset_index(drop=True)

        return merged_df  
if __name__ == "__main__":
    LABELED_PATH = "data/processed/labeled_real.csv"
    SYNTHETIC_PATH = "data/synthetic/synthetic_students.csv"
    OUTPUT_PATH = "data/processed/merged_final.csv"

    merger = DataMerger(LABELED_PATH, SYNTHETIC_PATH)
    merged_df = merger.merge()
    merged_df = merged_df.reindex(columns=['Language1','Language2','Science','Maths','History','Geography','career','data_source'])
    merged_df.to_csv(OUTPUT_PATH, index=False)

    print("Merged dataset created successfully.")
    print(merged_df["data_source"].value_counts())
    
    print(merged_df.shape)
    print(merged_df.isnull().sum())
    print(merged_df['career'].value_counts())
    print(merged_df.groupby("data_source")['career'].value_counts())