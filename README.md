# Gaming for Investors

My app helps Investors decide which studies to invest in by analyzing commercial success, highest content output, and potential pricing power.

> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business (Fall 2026).

## Problem
Our users are investors who want to look past financials and analyze the productivity and success of various game devs. This information could be used to help make investment decisions. 

## What it does
My app answers three questions:
1. **Sub-question 1:** Which developers produce the most downloaded and played games?
2. **Sub-question 2:** Which developers are publishing high value content on a regular basis?
3. **Sub-question 3:** What is the average price a user could expect to pay after purchasing the game and buying cosmetics (using llm api).

## Data
The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle, collected in March 2025. The dataset is shared under the MIT License by its creator, artermiloff. This repo uses `steam_games.csv`, a smaller file made for the course: the 1,000 games with the most reviews.

## Built with
- Python and pandas, in Google Colab
- Claude
- SteamSpy
  
## How to run it
Click Open in Colab above, or open steam-gaming-for-investors in this repository in Google Colab.
Put steam_games.csv (in this repository) in your Google Drive, in the same folder as the notebook.
Get a free Gemini API key at aistudio.google.com (use a personal Gmail account). In Colab, click the key icon on the left (Secrets), add a secret named GOOGLE_API_KEY with your key as its value, and turn on Notebook access.
Choose Runtime → Run all. Allow access to Google Drive when Colab asks. The last cell takes about 30 seconds.

## Example output
Sub Question 2: Consistancy
This section measures how often each developer releases games. For every studio already on the list, it finds all of that studio's games in your steam_games.csv file (a 1,000-game dataset, not the top 100), sorts their release years, and computes the number of years between each consecutive pair of releases. It then averages those gaps into one figure per studio, stored as avg_release_gap_years, and counts how many games the studio has in the dataset. A studio with a gap of 0.25 years is releasing roughly four games a year, while a studio with a gap of 12 years is releasing one game about every twelve years. The table is sorted so the fastest release cadences appear first. Studios with only one game in the file get no gap, since a gap needs at least two releases.

Two caveats are worth knowing before you present this. First, the release gap comes from the CSV, while the popularity score comes from the top 100, so the two measures cover different sets of games. Second, the average gap is sensitive to outliers. Facepunch's 12-year figure rests on just two games, so a single long pause can make a studio look slow even when it's otherwise active.


for developer, stats in developer_stats.items():
    developer_games = games[games["developers"] == developer]  # this developer's games in the CSV
    stats["csv_game_count"] = len(developer_games)

    release_years = sorted(developer_games["release_year"])  # earliest first
    if len(release_years) >= 2:
        # pair each year with the next one and take the difference
        year_gaps = [later - earlier for earlier, later in zip(release_years, release_years[1:])]
        stats["avg_release_gap_years"] = round(sum(year_gaps) / len(year_gaps), 2)
    else:
        stats["avg_release_gap_years"] = None  # need 2+ games to have a gap

# Show the table (fastest releasers first)
step2_table = pd.DataFrame.from_dict(developer_stats, orient="index")
step2_table.index.name = "developer"
step2_table.sort_values("avg_release_gap_years")

op100_game_count	avg_popularity_score	csv_game_count	avg_release_gap_years
developer				
DICE	2	0.027	5	0.25
CAPCOM Co., Ltd.	3	0.055	16	0.67
FromSoftware, Inc.	3	0.055	6	1.80
CD PROJEKT RED	2	0.077	3	2.50
Wargaming Group Limited	2	0.045	3	2.50
Valve	11	0.217	8	2.57
Bohemia Interactive	2	0.091	3	5.00
Endnight Games Ltd	2	0.035	2	6.00
Facepunch Studios	2	0.155	2	12.00



## AI Use Disclosure
I used AI tools: Yes
Tools: Claude
What I asked: I wrote each idea and used Claude Code to develop the best ideas for the project. Using code from the class, I made a draft and had Claude make it more efficient. I learned more functions and techniques to make processes more efficient. For example, groupby. What I designed and wrote entirely myself: the project idea and the recommendation.
I understand every line of code I am submitting: Yes

## Author
Jai Janarious
```

