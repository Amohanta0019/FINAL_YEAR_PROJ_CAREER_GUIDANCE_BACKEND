import pandas as pd
from eda.eda_cleaning import *
from eda.eda_visual import *

DATA_PATH = r'E:\Project_FinalYr\ML_Model\data\processed\merged_final.csv'

df = pd.read_csv(DATA_PATH)
#print(df.info())
#print(df.describe())
df = replace_invalid_zeros(df)
df = handling_missing_vals(df)
df = cap_outliers(df)
df = drop_unnecessary_cols(df)

plot_distributions(df)
plot_correlation(df)
plot_career_means(df)

df.to_csv("data/processed/merged_cleaned.csv", index=False)

print("EDA cleaning completed.")