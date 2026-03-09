import pandas as pd
from pathlib import Path

FILE_PATH = "fb_ads_president_scored_anon 2.csv"
MISSING_TOKENS = {"", "na", "n/a", "null", "none"}


def load_data(file_path):
    df = pd.read_csv(file_path, keep_default_na=True)
    return df


def normalize_missing_values(df):
    df = df.copy()

    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].astype(str).str.strip()
            df[col] = df[col].replace(list(MISSING_TOKENS), pd.NA)
            df[col] = df[col].replace("nan", pd.NA)

    return df


def infer_column_type(series):
    non_missing = series.dropna()

    if non_missing.empty:
        return "empty"

    sample = non_missing.astype(str)

    numeric_check = pd.to_numeric(sample, errors="coerce")
    if numeric_check.notna().all():
        return "numeric"

    date_check = pd.to_datetime(sample, errors="coerce")
    if date_check.notna().all():
        return "date"

    if sample.str.startswith("{").all() and sample.str.contains("lower_bound").all():
        return "range_text"

    if sample.str.startswith("[").all() and sample.str.endswith("]").all():
        return "list_text"

    unique_ratio = sample.nunique() / len(sample)
    if unique_ratio > 0.95 and len(sample) > 20:
        return "identifier"

    if sample.str.contains("page_id_").any():
        return "identifier"

    return "categorical_text"


def numeric_summary(series):
    numeric_series = pd.to_numeric(series, errors="coerce").dropna()

    if numeric_series.empty:
        return None

    return {
        "count": int(numeric_series.count()),
        "mean": numeric_series.mean(),
        "min": numeric_series.min(),
        "max": numeric_series.max(),
        "median": numeric_series.median(),
        "std_dev": numeric_series.std(),   # sample standard deviation
    }


def categorical_summary(series):
    clean_series = series.dropna().astype(str)

    if clean_series.empty:
        return {
            "count": 0,
            "unique": 0,
            "mode": None,
            "mode_frequency": 0,
            "top5": pd.Series(dtype="int64"),
        }

    value_counts = clean_series.value_counts()
    mode_value = value_counts.index[0]
    mode_frequency = int(value_counts.iloc[0])

    return {
        "count": int(clean_series.count()),
        "unique": int(clean_series.nunique()),
        "mode": mode_value,
        "mode_frequency": mode_frequency,
        "top5": value_counts.head(5),
    }


def print_dataset_overview(df):
    print("=" * 70)
    print("DATASET OVERVIEW")
    print("=" * 70)
    print(f"Total rows   : {df.shape[0]}")
    print(f"Total columns: {df.shape[1]}")

    print("\nColumn names:")
    for col in df.columns:
        print(f"- {col}")

    print("\nDataFrame info:")
    print(df.info())

    print("\nRaw pandas dtypes:")
    print(df.dtypes)


def print_missing_summary(df):
    print("\n" + "=" * 70)
    print("MISSING VALUES BY COLUMN")
    print("=" * 70)

    missing_counts = df.isna().sum()
    missing_percentages = (missing_counts / len(df)) * 100

    for col in df.columns:
        print(
            f"{col}: {missing_counts[col]} ({missing_percentages[col]:.2f}%)")


def print_describe_outputs(df):
    print("\n" + "=" * 70)
    print("PANDAS DESCRIBE() - NUMERIC COLUMNS")
    print("=" * 70)
    print(df.describe())

    print("\n" + "=" * 70)
    print("PANDAS DESCRIBE() - ALL COLUMNS")
    print("=" * 70)
    print(df.describe(include="all"))


def analyze_columns(df):
    print("\n" + "=" * 70)
    print("COLUMN-BY-COLUMN DESCRIPTIVE STATISTICS")
    print("=" * 70)

    for col in df.columns:
        series = df[col]
        inferred_type = infer_column_type(series)
        missing_count = int(series.isna().sum())
        non_missing_count = int(series.notna().sum())

        print("\n" + "-" * 70)
        print(f"Column name            : {col}")
        print(f"Inferred data type     : {inferred_type}")
        print(f"Non-missing value count: {non_missing_count}")
        print(f"Missing value count    : {missing_count}")

        if inferred_type == "numeric":
            stats = numeric_summary(series)
            if stats is None:
                print("No valid numeric values found.")
            else:
                print(f"Count                  : {stats['count']}")
                print(f"Mean                   : {stats['mean']:.6f}")
                print(f"Minimum                : {stats['min']:.6f}")
                print(f"Maximum                : {stats['max']:.6f}")
                print(f"Median                 : {stats['median']:.6f}")
                print(f"Standard deviation     : {stats['std_dev']:.6f}")
        else:
            stats = categorical_summary(series)
            print(f"Count                  : {stats['count']}")
            print(f"Unique values          : {stats['unique']}")
            print(f"Mode                   : {stats['mode']}")
            print(f"Mode frequency         : {stats['mode_frequency']}")
            print("Top 5 values by frequency:")
            for value, freq in stats["top5"].items():
                print(f"  - {value}: {freq}")


def main():
    csv_path = Path(__file__).resolve().parent / FILE_PATH
    df = load_data(csv_path)
    df = normalize_missing_values(df)

    print_dataset_overview(df)
    print_missing_summary(df)
    print_describe_outputs(df)
    analyze_columns(df)


if __name__ == "__main__":
    main()
