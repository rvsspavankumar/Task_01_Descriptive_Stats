Findings: Facebook Political Ads Dataset (2024 U.S. Presidential Election)

Dataset Scope

This analysis examines a dataset of 246,745 Facebook political advertisement records with 40 variables describing ad metadata, message classification indicators, and campaign-related attributes. Each row represents a single advertisement purchase referencing one or more U.S. presidential candidates. The dataset includes information such as the organization running the ad, the ad creation date, estimated audience reach, platform distribution, and machine-coded indicators of message type and political topics.

Before performing statistical analysis, the dataset was explored using both a pure Python implementation and a Pandas-based approach. This allowed a clearer understanding of the dataset structure and ensured that the descriptive statistics produced by both methods were consistent.

⸻

Data Quality and Completeness

Overall, the dataset shows very high completeness, with most variables containing no missing values. Only three fields show measurable missingness:
• ad_delivery_stop_time: 2,159 missing values (0.87%)
• bylines: 1,009 missing values (0.41%)
• estimated_audience_size: 579 missing values (0.23%)

These missing values are relatively small compared to the overall dataset size. The absence of ad_delivery_stop_time likely indicates advertisements that were still active at the time of data collection or records where the platform did not log an end time. Missing values in the bylines field may correspond to ads where the sponsoring organization was not clearly recorded or was removed during dataset anonymization.

Aside from these fields, the dataset is highly complete, which makes it suitable for descriptive statistical analysis and exploratory research.

⸻

Concentration of Advertising Activity

A key pattern visible in the dataset is the high concentration of advertising activity among a small number of pages. The five most frequent advertisers in the dataset are: 1. Kamala Harris — 55,503 ads 2. Donald J. Trump — 23,988 ads 3. Joe Biden — 14,822 ads 4. The Daily Scroll — 10,461 ads 5. Kamala HQ — 7,564 ads

Together, these organizations account for a substantial share of the total advertisements in the dataset. This distribution suggests that political advertising on Facebook is dominated by a limited set of high-output campaign entities and affiliated organizations. Rather than a broad distribution of independent advertisers, the ecosystem appears to revolve around a few central campaign actors who generate large volumes of ads.

Such concentration is common in digital campaign environments where official campaign accounts and major political organizations maintain continuous advertising activity throughout the election cycle.

⸻

Temporal Patterns in Ad Creation

The ad creation dates in the dataset range from July 6, 2021 to November 5, 2024. This timeline spans several years leading up to the presidential election, indicating that political messaging on social media platforms begins long before the final months of an election.

The extended timeline suggests that campaigns use Facebook advertising as a long-term communication tool rather than a short-term election push. Early advertisements may serve purposes such as:
• building candidate recognition
• testing messaging strategies
• targeting early supporter groups
• fundraising and volunteer mobilization

As election cycles progress, advertising activity often intensifies as campaigns shift from awareness-building toward persuasion and voter mobilization.

⸻

Message Strategy Indicators

The dataset contains several binary indicators that categorize the type of message each advertisement contains. Summing these indicators reveals clear patterns in messaging strategies.

The most common message categories are: 1. Call-to-action (CTA) — 141,328 ads 2. Advocacy messaging — 135,372 ads 3. Issue-focused messaging — 94,170 ads

These results suggest that campaigns rely heavily on advertisements designed to encourage audience action rather than simply present informational content. Call-to-action messages typically encourage behaviors such as visiting campaign websites, donating, registering to vote, or sharing political content.

Advocacy messages, which express support for a candidate or policy position, also appear frequently. In contrast, purely image-based messages are less dominant in the dataset, indicating that most advertisements aim to communicate a clear political stance or prompt engagement.

⸻

Political Topic Emphasis

The dataset also includes indicators representing the political topics discussed in each advertisement. When these indicators are aggregated, several themes emerge as the most common.

The five most frequent topics are: 1. Economy — 30,133 ads 2. Health — 26,942 ads 3. Social and cultural issues — 26,115 ads 4. Women’s issues — 19,964 ads 5. Public safety — 8,321 ads

These topic distributions align with policy areas that often dominate national political discourse. Economic policy and healthcare are consistently major voter concerns, which may explain their prominence in campaign messaging. Social and cultural topics also appear frequently, reflecting the increasing role of identity-related narratives in political communication.

Overall, the distribution suggests that campaigns attempt to balance policy discussion with broader social narratives when crafting advertising messages.

⸻

Spending Distribution

One limitation of the dataset is that the spend field is not stored as exact numeric values. Instead, spending amounts are represented as ranges, such as: {'lower_bound': '0', 'upper_bound': '99'}

Because of this structure, precise spending totals cannot be computed directly. However, by extracting the lower-bound values of these ranges, it is possible to approximate spending patterns.

Using this approximation:
• Mean lower-bound spending: 921.95
• Median lower-bound spending: 0
• Most frequent lower bound: 0 (135,950 ads)

These values indicate that most advertisements fall into the lowest spending bracket. This suggests that many campaigns may use small-budget, highly targeted ads, possibly designed to reach narrow audience segments rather than mass audiences.

At the same time, the presence of higher spending brackets indicates that some advertisements are funded at significantly larger levels, producing a long-tailed distribution typical of digital advertising environments.

⸻

Interpretation Notes

Several variables in the dataset require careful interpretation because of how they are encoded.

Fields such as spend, impressions, and estimated_audience_size are stored as range-based text structures rather than exact numeric values. While these formats protect precise financial information, they limit the ability to compute exact averages or totals.

Additionally, fields like publisher_platforms and illuminating_mentions contain list-like text representations rather than normalized relational structures. As a result, counts derived from these columns represent encoded labels rather than structured relational entities.

Recognizing these structural characteristics is important when interpreting statistical outputs from the dataset.

⸻

Conclusion

The dataset reveals several notable patterns in Facebook political advertising during the 2024 U.S. presidential election cycle. Advertising activity is highly concentrated among a small number of campaign organizations, suggesting that a limited group of major actors dominates the platform’s political advertising landscape.

Campaign messaging appears to emphasize call-to-action and advocacy strategies, indicating that many advertisements are designed to mobilize supporters rather than simply communicate information. The most common policy topics—economy, health, and social issues—reflect themes that frequently appear in national political debates.

The data also shows that advertising activity occurs over an extended timeline, spanning several years before the election itself. This pattern suggests that digital political advertising is used as a continuous communication strategy rather than a short-term election tactic.

Taken together, these findings illustrate how modern political campaigns use digital advertising platforms to maintain sustained messaging efforts, target audiences with varying spending levels, and frame political narratives around key policy issues throughout the election cycle.
