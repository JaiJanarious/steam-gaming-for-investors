# Dividends from Devs

My app helps investors decide which game studios to invest in by checking how popular each developer's games are, how often it releases new games, and how well players rate its work.

> A course project for MIST 4600: Computer Programming in Business at the University of Georgia's Terry College of Business, Fall 2026.

## Problem

Investors who want to look past financials need a way to compare how successful and productive game developers are. Steam sales and player data are public, but comparing studios across dozens of games by hand is slow. This app puts those signals in one table.

## What it does

The app answers three sub-questions with pandas, then uses the Gemini API to write a bull and bear pitch for a studio the user picks.

| # | Sub-question | How the app answers it |
|---|---|---|
| 1 | **Popularity:** which developers are creating successful games? | Pulls the top 100 games of all time from SteamSpy and scores each one from 0 to 1 using concurrent users, average playtime, and owners. Averages the scores for developers with 2+ games in the top 100 (`avg_popularity_score`). |
| 2 | **Releases:** what is the average release rate, and which developers produce at or above it? | Finds the average gap in years between each developer's consecutive releases in `steam_games.csv` (`avg_release_gap_years`). The market benchmark is the average gap across every developer in the CSV with 2+ games. A developer is at or above market pace if its gap is at or below that benchmark (`at_or_above_market_pace`). A gap of 0.25 means about four games a year. |
| 3 | **Ratings:** what developers are consistently putting out highly rated content? | Computes each developer's review-weighted percent positive across its games that have at least one review, so games with more reviews count for more (`weighted_pct_positive`). |
| Conclusion | **Thesis:** what are the strengths and weaknesses of each shortlisted firm? | Sends the studio's numbers to Gemini, which writes a short bull pitch and bear pitch. |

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

These tables come from a saved run of the notebook. Each table shows a subset of the columns the cell prints. The Gemini pitch is not part of the saved output, so it is not shown here.

### Sub-question 1: Popularity

| developer | top100_game_count | avg_popularity_score |
|---|---|---|
| Valve | 11 | 0.211 |
| Facepunch Studios | 2 | 0.151 |
| Bohemia Interactive | 2 | 0.085 |
| CD PROJEKT RED | 2 | 0.074 |
| FromSoftware, Inc. | 3 | 0.054 |
| CAPCOM Co., Ltd. | 3 | 0.052 |
| Wargaming Group Limited | 3 | 0.035 |
| Endnight Games Ltd | 2 | 0.034 |
| DICE | 2 | 0.026 |

### Sub-question 2: Releases

Market average gap: 3.46 years

| developer | csv_game_count | avg_release_gap_years | at_or_above_market_pace |
|---|---|---|---|
| DICE | 5 | 0.25 | True |
| CAPCOM Co., Ltd. | 16 | 0.67 | True |
| FromSoftware, Inc. | 6 | 1.80 | True |
| CD PROJEKT RED | 3 | 2.50 | True |
| Wargaming Group Limited | 3 | 2.50 | True |
| Valve | 8 | 2.57 | True |
| Bohemia Interactive | 3 | 5.00 | False |
| Endnight Games Ltd | 2 | 6.00 | False |
| Facepunch Studios | 2 | 12.00 | False |

### Sub-question 3: Ratings

| developer | reviewed_game_count | total_reviews | weighted_pct_positive |
|---|---|---|---|
| Endnight Games Ltd | 2 | 739,121 | 92.7 |
| FromSoftware, Inc. | 6 | 1,399,311 | 92.3 |
| Facepunch Studios | 2 | 1,978,866 | 91.5 |
| CD PROJEKT RED | 3 | 1,507,265 | 90.5 |
| CAPCOM Co., Ltd. | 16 | 1,211,791 | 86.7 |
| Valve | 8 | 12,579,456 | 85.4 |
| Bohemia Interactive | 3 | 585,603 | 81.6 |
| Wargaming Group Limited | 3 | 375,628 | 79.0 |
| DICE | 5 | 711,872 | 69.0 |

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
- **What I asked:** I used code from the class to make a first draft, then had Claude make it more efficient. Along the way I learned new functions and techniques, such as `groupby`.
- **What I designed and wrote entirely myself:** the project idea, the sub-questions, and the recommendation.
- **I understand every line of code I am submitting:** Yes

## Author

Jai Janarious · MIST 4600, Fall 2026
