import pandas as pd
import numpy as  np

def handling_missing_vals(df):
    df= df.copy()

    numeric_cols = df.select_dtypes(include=np.number).columns
    label_cols = df.select_dtypes(exclude=np.number).columns

    for cols in numeric_cols:
        df[cols] = df[cols].fillna(df[cols].median())
    
    for cols in label_cols:
        df[cols] = df[cols].fillna(df[cols].mode()[0])
    
    return df

def replace_invalid_zeros(df,threshold=5):
    df= df.copy()
    numeric_cols = df.select_dtypes(include=np.number).columns
    
    for cols in numeric_cols:
        zero_ratio = (df[cols]==0).mean()
        
        if zero_ratio > threshold/100:
            print(f"[INFO] Replacing zeros in {cols}")
            df.loc[df[cols] == 0, cols] = np.nan

    return df

def cap_outliers(df):
    df = df.copy()
    numeric_cols = df.select_dtypes(include=np.number).columns

    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        df[col] = df[col].clip(lower, upper)

    return df

def drop_unnecessary_cols(df):
    return df.drop(columns=["data_source"])










