import pandas as pd
from synthetic_data.generator import SyntheticDataGenerator

REAL_DATA_PATH = "data/processed/labeled_real.csv"
OUTPUT_PATH = "data/synthetic/synthetic_students.csv"

real_df = pd.read_csv(REAL_DATA_PATH)

generator = SyntheticDataGenerator(real_df)

synthetic_df = generator.generate(n_samples=3000)

synthetic_df.to_csv(OUTPUT_PATH, index=False)

print("Synthetic data generated successfully.")
print(synthetic_df['career'].value_counts())

