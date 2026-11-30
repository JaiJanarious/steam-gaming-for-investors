# Gaming for Investors

My app helps investors decide which game studios to invest in by checking how commercially successful each developer is, how much content it releases, and how much pricing power its games have.

> A course project for MIST 4600: Computer Programming in Business at the University of Georgia's Terry College of Business, Fall 2026.

## Problem

Investors who want to look past financials need a way to compare how successful and productive game developers are. That information can help them make investment decisions.

## What it does

The app answers three sub-questions with the data.

| # | Sub-question | How the app answers it |
|---|---|---|
| 1 | **Success:** which developers produce the most downloaded and played games? | Counts each developer's games in the top 100 and their average popularity score (`op100_game_count`, `avg_popularity_score`) |
| 2 | **Consistency:** which developers publish high-value content on a regular basis? | Finds the gap in years between each developer's consecutive releases and averages them (`avg_release_gap_years`) |
| 3 | **Price:** what average price can a user expect to pay after buying the game and its cosmetics? | Uses an LLM API to answer the question |

## Data

The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle (collected March 2025), shared under the MIT License by its creator, artermiloff. This repo uses `steam_games.csv`, a smaller file made for the course: the 1,000 games with the most reviews.

## How to run it

1. Open **steam-gaming-for-investors** in this repository in [Google Colab](https://colab.research.google.com).
2. Put `steam_games.csv` (in this repository) in your Google Drive, in the same folder as the notebook.
3. Get a free Gemini API key at [aistudio.google.com](https://aistudio.google.com) (use a personal Gmail account). In Colab, click the key icon on the left (Secrets), add a secret named `GOOGLE_API_KEY` with your key as its value, and turn on **Notebook access**.
4. Choose **Runtime → Run all**. Allow access to Google Drive when Colab asks. The last cell takes about 30 seconds.

## Example output

**Sub-question 2: consistency.** This section measures how often each developer releases games. For every studio on the list, it finds that studio's games in `steam_games.csv` (a 1,000-game dataset, not the top 100), sorts their release years, and averages the years between each consecutive pair. A gap of 0.25 years means roughly four games a year, while a gap of 12 years means one game about every twelve years. Studios with only one game in the file get no gap. The table is sorted with the fastest release cadences first.

| developer | op100_game_count | avg_popularity_score | csv_game_count | avg_release_gap_years |
|---|---|---|---|---|
| DICE | 2 | 0.027 | 5 | 0.25 |
| CAPCOM Co., Ltd. | 3 | 0.055 | 16 | 0.67 |
| FromSoftware, Inc. | 3 | 0.055 | 6 | 1.80 |
| CD PROJEKT RED | 2 | 0.077 | 3 | 2.50 |
| Wargaming Group Limited | 2 | 0.045 | 3 | 2.50 |
| Valve | 11 | 0.217 | 8 | 2.57 |
| Bohemia Interactive | 2 | 0.091 | 3 | 5.00 |
| Endnight Games Ltd | 2 | 0.035 | 2 | 6.00 |
| Facepunch Studios | 2 | 0.155 | 2 | 12.00 |

## Built with

- Python and [pandas](https://pandas.pydata.org/), in Google Colab
- [Google Gemini API](https://ai.google.dev/) for the price question
- Claude
- SteamSpy

## AI Use Disclosure

- **I used AI tools:** Yes
- **Tools:** Claude
- **What I asked:** I wrote each idea, then used Claude Code to develop the best ones into a draft. I used code from the class to make a first draft, then had Claude make it more efficient. Along the way I learned new functions and techniques, such as `groupby`.
- **What I designed and wrote entirely myself:** the project idea and the recommendation.
- **I understand every line of code I am submitting:** Yes

## Author

Jai Janarious · MIST 4600, Fall 2026
