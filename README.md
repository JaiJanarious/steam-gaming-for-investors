# Gaming for Investors

My app helps investors decide which game studios to invest in by checking how popular each developer's games are, how often it releases new games, and how well players rate its work.

> A course project for MIST 4600: Computer Programming in Business at the University of Georgia's Terry College of Business, Fall 2026.

## Problem

Investors who want to look past financials need a way to compare how successful and productive game developers are. Steam sales and player data are public, but comparing studios across dozens of games by hand is slow. This app puts those signals in one table.

## What it does

The app answers three sub-questions with pandas, then uses the Gemini API to write a bull and bear pitch for a studio the user picks.

| # | Sub-question | How the app answers it |
|---|---|---|
| 1 | **Success:** which developers make the most popular games? | Pulls the top 100 games of all time from SteamSpy and scores each one from 0 to 1 using concurrent users, average playtime, and owners. Averages the scores for developers with 2+ games in the top 100 (`avg_popularity_score`). |
| 2 | **Consistency:** how often does each developer release games? | Finds the gap in years between each developer's consecutive releases in `steam_games.csv` and averages them (`avg_release_gap_years`). A gap of 0.25 means about four games a year. |
| 3 | **Ratings:** which developers consistently get well-reviewed games? | Computes each developer's review-weighted percent positive across its games, so games with more reviews count for more (`weighted_pct_positive`). |
| Conclusion | **Thesis:** what are each studio's strengths and risks? | Sends the studio's numbers to Gemini, which writes a short bull pitch and bear pitch. |

## Data

The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle (collected March 2025), shared under the MIT License by its creator, artermiloff. This repo uses `steam_games.csv`, a smaller file made for the course: the 1,000 games with the most reviews.

## How to run it

1. Open **steam-gaming-for-investors** in this repository in [Google Colab](https://colab.research.google.com).
2. Put `steam_games.csv` (in this repository) in your Google Drive, in the same folder as the notebook.
3. Get a free Gemini API key at [aistudio.google.com](https://aistudio.google.com) (use a personal Gmail account). In Colab, click the key icon on the left (Secrets), add a secret named `GOOGLE_API_KEY` with your key as its value, and turn on **Notebook access**.
4. Choose **Runtime → Run all**. Allow access to Google Drive when Colab asks.
5. The last cell pauses and asks you to type a studio name exactly as it appears in the list above it. Type one and press Enter to see the pitch.

The SteamSpy request needs an internet connection, and its data changes over time, so the popularity numbers may differ from the ones below.

## Example output

# **Sub-Question 2: Release Consistency**

This cell goes through each developer that passed the popularity filter and collects the release years of its games from `steam_games.csv`. It counts those games and, for developers with at least two, averages the gaps in years between consecutive releases. A smaller gap means faster releases, and the table is sorted so the fastest releasers appear first.

```python
def release_gaps(self):
    """Sub-question 2: average years between each studio's releases in the CSV."""
    for developer, stats in self.developer_stats.items():
        years = self.games.loc[self.games["developers"] == developer, "release_year"].sort_values()
        stats["csv_game_count"] = len(years)
        if len(years) >= 2:
            stats["avg_release_gap_years"] = round(float(years.diff().dropna().mean()), 2)
        else:
            stats["avg_release_gap_years"] = None  # a gap needs 2+ games
    return self.developer_stats


StudioAnalyzer.release_gaps = release_gaps  # attach to the class

analyzer.release_gaps()  # run Sub-question 2

step2_table = (
    pd.DataFrame.from_dict(analyzer.developer_stats, orient="index")[
        ["top100_game_count", "avg_popularity_score", "csv_game_count", "avg_release_gap_years"]
    ]
    .rename_axis("developer")
    .sort_values("avg_release_gap_years")
)
step2_table
```

**Output**

| developer | top100_game_count | avg_popularity_score | csv_game_count | avg_release_gap_years |
|---|---|---|---|---|
| DICE | 2 | 0.026 | 5 | 0.25 |
| CAPCOM Co., Ltd. | 3 | 0.052 | 16 | 0.67 |
| FromSoftware, Inc. | 3 | 0.054 | 6 | 1.80 |
| CD PROJEKT RED | 2 | 0.074 | 3 | 2.50 |
| Wargaming Group Limited | 3 | 0.035 | 3 | 2.50 |
| Valve | 11 | 0.211 | 8 | 2.57 |
| Bohemia Interactive | 2 | 0.085 | 3 | 5.00 |
| Endnight Games Ltd | 2 | 0.034 | 2 | 6.00 |
| Facepunch Studios | 2 | 0.151 | 2 | 12.00 |

## Limitations

- The dataset covers only the 1,000 most-reviewed games, so the release gaps and ratings reflect those games, not each studio's full catalog.
- The popularity score only counts developers with at least two games in SteamSpy's top 100.
- Gemini's pitches use only the numbers the app sends, plus general industry knowledge, so treat them as discussion starters, not investment advice.

## Built with

- Python, [pandas](https://pandas.pydata.org/), and `requests`, in Google Colab
- [SteamSpy API](https://steamspy.com/api.php) for top-100 game data
- [Google Gemini API](https://ai.google.dev/) for the bull and bear pitches
- Claude

## AI Use Disclosure

- **I used AI tools:** Yes
- **Tools:** Claude
- **What I asked:** I wrote each idea, then used Claude Code to develop the best ones into a draft. I used code from the class to make a first draft, then had Claude make it more efficient. Along the way I learned new functions and techniques, such as `groupby`.
- **What I designed and wrote entirely myself:** the project idea and the recommendation.
- **I understand every line of code I am submitting:** Yes

## Author

Jai Janarious · MIST 4600, Fall 2026
