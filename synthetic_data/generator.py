import numpy as np
import pandas as pd
from synthetic_data.config import SUBJECT_LIMITS, RANDOM_SEED
from career_label.label import assign_career

np.random.seed(RANDOM_SEED)


class SyntheticDataGenerator:
    """
    Generates synthetic student marks using
    real data statistics + domain constraints.
    """

    def __init__(self, real_df: pd.DataFrame):
        self.real_df = real_df
        self.stats = self._compute_stats()

    def _compute_stats(self):
        return {
            col: {
                "mean": self.real_df[col].mean(),
                "std": self.real_df[col].std()
            }
            for col in SUBJECT_LIMITS.keys()
        }

    def _generate_mark(self, subject):
        mean = self.stats[subject]["mean"]
        std = self.stats[subject]["std"]

        value = np.random.normal(mean, std)

        low, high = SUBJECT_LIMITS[subject]
        return round(max(low, min(high, value)), 2)

    def generate(self, n_samples: int) -> pd.DataFrame:
        records = []

        for _ in range(n_samples):
            record = {
                subject: self._generate_mark(subject)
                for subject in SUBJECT_LIMITS.keys()
            }
            record["career"] = assign_career(record)
            records.append(record)

        return pd.DataFrame(records)