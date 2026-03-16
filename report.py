import pandas as pd

def generate_report(df):
    report = {}
    report["Total Rows"] = len(df)
    report["Total Columns"] = len(df.columns)

    for col in df.select_dtypes(include=['float64','int64']).columns:
        report[f"{col}_sum"] = df[col].sum()
        report[f"{col}_avg"] = df[col].mean()

    report_df = pd.DataFrame(list(report.items()), columns=["Metric","Value"])
    return report_df