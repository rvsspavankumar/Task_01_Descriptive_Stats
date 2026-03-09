import csv
import math
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

FILE_PATH = "fb_ads_president_scored_anon 2.csv"
MISSING_TOKENS = {"", "na", "n/a", "null", "none"}


def load_data(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    return rows


def normalize_value(value):
    if value is None:
        return ""
    return str(value).strip()


def is_missing(value):
    normalized = normalize_value(value).lower()
    return normalized in MISSING_TOKENS


def organize_columns(rows):
    columns = defaultdict(list)
    for row in rows:
        for col, value in row.items():
            columns[col].append(normalize_value(value))
    return columns


def count_missing(values):
    return sum(1 for value in values if is_missing(value))


def infer_value_type(value):
    value = normalize_value(value)

    if is_missing(value):
        return "missing"

    try:
        float(value)
        return "numeric"
    except ValueError:
        pass

    if len(value) == 10 and value[4] == "-" and value[7] == "-":
        year, month, day = value[:4], value[5:7], value[8:10]
        if year.isdigit() and month.isdigit() and day.isdigit():
            return "date"

    if value.startswith("{") and value.endswith("}") and "lower_bound" in value:
        return "range_text"

    if value.startswith("[") and value.endswith("]"):
        return "list_text"

    return "text"


def is_numeric(value):
    if is_missing(value):
        return False
    try:
        float(normalize_value(value))
        return True
    except ValueError:
        return False


def compute_numeric_stats(values):
    numbers = [float(normalize_value(value))
               for value in values if is_numeric(value)]

    if not numbers:
        return None

    count = len(numbers)
    mean_value = sum(numbers) / count
    min_value = min(numbers)
    max_value = max(numbers)
    median_value = median(numbers)

    if count > 1:
        variance = sum((number - mean_value) **
                       2 for number in numbers) / (count - 1)
        std_dev = math.sqrt(variance)
    else:
        std_dev = 0.0

    return {
        "count": count,
        "mean": mean_value,
        "min": min_value,
        "max": max_value,
        "median": median_value,
        "std_dev": std_dev,
    }


def compute_categorical_stats(values):
    clean_values = [normalize_value(value)
                    for value in values if not is_missing(value)]
    count = len(clean_values)
    counter = Counter(clean_values)
    unique_values = len(counter)
    mode_value = counter.most_common(1)[0] if counter else None
    top5 = counter.most_common(5)

    return {
        "count": count,
        "unique": unique_values,
        "mode": mode_value,
        "top5": top5,
    }


def infer_column_type(values):
    non_missing_values = [normalize_value(
        value) for value in values if not is_missing(value)]

    if not non_missing_values:
        return "empty"

    inferred_types = [infer_value_type(value) for value in non_missing_values]
    type_counts = Counter(inferred_types)
    most_common_type, most_common_count = type_counts.most_common(1)[0]

    unique_ratio = len(set(non_missing_values)) / len(non_missing_values)
    lower_name_hint = " ".join(non_missing_values[:5]).lower()

    if most_common_type == "numeric":
        return "numeric"
    if most_common_type == "date":
        return "date"
    if most_common_type == "range_text":
        return "range_text"
    if most_common_type == "list_text":
        return "list_text"
    if unique_ratio > 0.95 and len(non_missing_values) > 20:
        return "identifier"
    if "page_id_" in lower_name_hint:
        return "identifier"
    return "categorical_text"


def format_stat(value):
    if isinstance(value, float):
        return f"{value:.6f}"
    return str(value)


def print_dataset_summary(rows, columns):
    print("=" * 70)
    print("DATASET OVERVIEW")
    print("=" * 70)
    print(f"Total rows   : {len(rows)}")
    print(f"Total columns: {len(columns)}")
    print("\nColumn names:")
    for column_name in columns:
        print(f"- {column_name}")


def print_missing_summary(columns):
    print("\n" + "=" * 70)
    print("MISSING VALUES BY COLUMN")
    print("=" * 70)
    for column_name, values in columns.items():
        missing_count = count_missing(values)
        missing_pct = (missing_count / len(values)) * 100 if values else 0
        print(f"{column_name}: {missing_count} ({missing_pct:.2f}%)")


def analyze_columns(columns):
    print("\n" + "=" * 70)
    print("COLUMN-BY-COLUMN DESCRIPTIVE STATISTICS")
    print("=" * 70)

    for column_name, values in columns.items():
        column_type = infer_column_type(values)
        missing_count = count_missing(values)
        non_missing_count = len(values) - missing_count

        print("\n" + "-" * 70)
        print(f"Column name            : {column_name}")
        print(f"Inferred data type     : {column_type}")
        print(f"Non-missing value count: {non_missing_count}")
        print(f"Missing value count    : {missing_count}")

        if column_type == "numeric":
            stats = compute_numeric_stats(values)
            if stats is None:
                print("No valid numeric values found.")
            else:
                print("Mean                   :", format_stat(stats["mean"]))
                print("Minimum                :", format_stat(stats["min"]))
                print("Maximum                :", format_stat(stats["max"]))
                print("Median                 :", format_stat(stats["median"]))
                print("Standard deviation     :",
                      format_stat(stats["std_dev"]))
        else:
            stats = compute_categorical_stats(values)
            print("Unique values          :", stats["unique"])
            if stats["mode"]:
                mode_value, mode_frequency = stats["mode"]
                print("Mode                   :", mode_value)
                print("Mode frequency         :", mode_frequency)
            else:
                print("Mode                   : None")
                print("Mode frequency         : 0")

            print("Top 5 values by frequency:")
            for value, frequency in stats["top5"]:
                print(f"  - {value}: {frequency}")


def main():
    csv_path = Path(__file__).resolve().parent / FILE_PATH
    rows = load_data(csv_path)
    columns = organize_columns(rows)

    print_dataset_summary(rows, columns)
    print_missing_summary(columns)
    analyze_columns(columns)


if __name__ == "__main__":
    main()
