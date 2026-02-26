import pandas as pd

def load_data(file_path):
    try:
        data = pd.read_csv(file_path)
        print("Data loaded successfully.")
        return data
    except Exception as e:
        print(f"An error occurred while loading the data: {e}")
        return None

def clean_data(df):
    df = df.rename(columns={'Geograpgy': 'Geography', 'Hindi': 'Language1', 'English': 'Language2'})
    df = df.fillna(df.mean(numeric_only=True))
    df = df.drop_duplicates()
    print("Data cleaned successfully.")
    return df

