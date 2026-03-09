import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

FILE_PATH = "fb_ads_president_scored_anon 2.csv"


def load_data():
    path = Path(__file__).resolve().parent / FILE_PATH
    df = pd.read_csv(path)
    return df


def plot_top_advertisers(df):
    top_pages = df["page_name"].value_counts().head(10)

    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_pages.values, y=top_pages.index)

    plt.title("Top Political Pages by Number of Ads")
    plt.xlabel("Number of Ads")
    plt.ylabel("Page Name")

    plt.tight_layout()
    plt.show()


def plot_ads_over_time(df):
    df["ad_creation_time"] = pd.to_datetime(df["ad_creation_time"])

    ads_by_day = df.groupby(df["ad_creation_time"].dt.date).size()

    plt.figure(figsize=(12, 6))
    ads_by_day.plot()

    plt.title("Ad Creation Over Time")
    plt.xlabel("Date")
    plt.ylabel("Number of Ads")

    plt.tight_layout()
    plt.show()


def plot_topic_distribution(df):
    topic_cols = [
        "illuminating_topic_covid",
        "illuminating_topic_economy",
        "illuminating_topic_education",
        "illuminating_topic_environment",
        "illuminating_topic_health",
        "illuminating_topic_immigration",
        "illuminating_topic_race_and_ethnicity",
        "illuminating_topic_social_and_cultural",
        "illuminating_topic_womens_issue"
    ]

    topic_counts = df[topic_cols].sum().sort_values(ascending=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(x=topic_counts.values, y=topic_counts.index)

    plt.title("Distribution of Political Topics in Ads")
    plt.xlabel("Number of Ads")
    plt.ylabel("Topic")

    plt.tight_layout()
    plt.show()


def plot_message_types(df):
    msg_cols = [
        "illuminating_msg_type_advocacy",
        "illuminating_msg_type_issue",
        "illuminating_msg_type_attack",
        "illuminating_msg_type_image",
        "illuminating_msg_type_cta"
    ]

    msg_counts = df[msg_cols].sum()

    plt.figure(figsize=(8, 6))
    sns.barplot(x=msg_counts.index, y=msg_counts.values)

    plt.title("Message Type Distribution")
    plt.ylabel("Number of Ads")

    plt.xticks(rotation=30)

    plt.tight_layout()
    plt.show()


def main():
    df = load_data()

    plot_top_advertisers(df)
    plot_ads_over_time(df)
    plot_topic_distribution(df)
    plot_message_types(df)


if __name__ == "__main__":
    main()
