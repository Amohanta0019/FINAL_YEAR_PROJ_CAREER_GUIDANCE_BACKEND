from data_cleaning.read_file import load_data, clean_data

def assign_career(row):
    if row['Science'] >= 75 and row['Maths'] >= 75:
        return 'Engineering'
    elif row['Science'] >= 80:
        return 'Medical'
    elif row['Language1'] >= 70 and row['Language2'] >= 70:
        return 'Literature'
    elif row['Maths'] >= 60:
        return 'Commerce'
    elif row['History'] >= 70:
        return 'Arts'
    elif row['Geography'] >= 70 and row['Science'] >= 50 and row['Maths'] >= 50:
        return 'Sciences'
    else:
        return 'Defence'

if __name__ == "__main__":
    file_path = r"E:\Project_FinalYr\ML_Model\data\raw\results.csv"

    df = load_data(file_path)
    df = clean_data(df)

    df['career'] = df.apply(assign_career, axis=1)
    df.to_csv("data/processed/labeled_real.csv", index=False)
    print(df.head())