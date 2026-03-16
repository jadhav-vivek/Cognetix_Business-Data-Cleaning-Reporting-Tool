import pandas as pd
from cleaner import clean_data
from report import generate_report

def load_dataset(file_path):
    if file_path.endswith(".csv"):
        return pd.read_csv(file_path)
    elif file_path.endswith(".xlsx"):
        return pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file format")

def main():
    file_path = input("Enter dataset path (CSV or Excel): ")
    df = load_dataset(file_path)

    cleaned_df = clean_data(df)
    report = generate_report(cleaned_df)

    cleaned_df.to_csv("cleaned_data.csv", index=False)
    report.to_csv("summary_report.csv", index=False)

    print("Cleaned dataset saved as cleaned_data.csv")
    print("Summary report saved as summary_report.csv")

if __name__ == "__main__":
    main()