"""Dividends from Devs - Streamlit app.

Ranks Steam game studios on popularity, release cadence, and review ratings,
then asks Gemini for a bull and bear pitch on a chosen studio.
"""

import os

import pandas as pd
import requests
import streamlit as st
from google import genai

st.set_page_config(page_title="Dividends from Devs", layout="wide")
st.title("Dividends from Devs")
st.write(
    "This app helps investors identify game studios that create exceptional "
    "content on a consistent basis."
)

# The CSV lives in the same folder as this script in your GitHub repo.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "steam_games.csv")
STEAMSPY_URL = "https://steamspy.com/api.php?request=top100forever"
GEMINI_MODEL = "gemini-flash-lite-latest"


@st.cache_data
def load_games():
    return pd.read_csv(CSV_PATH)


@st.cache_data(ttl=3600)
def load_top_games():
    response = requests.get(STEAMSPY_URL, timeout=30).json()  # dict: appid -> game info
    return pd.DataFrame(response.values())


def release_gap(years):
    """Average years between consecutive releases, or None if fewer than 2 games."""
    years = sorted(years)
    if len(years) < 2:
        return None
    gaps = [later - earlier for earlier, later in zip(years, years[1:])]
    return round(sum(gaps) / len(gaps), 2)


def build_tables(top_games, games):
    # --- Sub-question 1: popularity (SteamSpy top 100) ---
    top_games = top_games.copy()
    for col in ["ccu", "average_forever"]:
        top_games[col] = pd.to_numeric(top_games[col])

    # SteamSpy owners is a range like "50,000,000 .. 100,000,000"; use the midpoint.
    owner_range = top_games["owners"].str.replace(",", "").str.split(" .. ", expand=True)
    top_games["owners_midpoint"] = (
        owner_range[0].astype(int) + owner_range[1].astype(int)
    ) / 2

    # Scale each metric to 0-1 (biggest = 1), then average the three.
    popularity_columns = ["ccu", "average_forever", "owners_midpoint"]
    scaled = top_games[popularity_columns] / top_games[popularity_columns].max()
    top_games["popularity_score"] = scaled.mean(axis=1)

    # Keep developers with 2+ games in the top 100.
    popularity = (
        top_games.groupby("developer")["popularity_score"]
        .agg(top100_game_count="count", avg_popularity_score="mean")
    )
    popularity = popularity[popularity["top100_game_count"] >= 2].copy()
    popularity["avg_popularity_score"] = popularity["avg_popularity_score"].round(3)

    # --- Sub-questions 2 and 3: release cadence and ratings (CSV) ---
    rows = {}
    for developer, pop in popularity.iterrows():
        dev_games = games[games["developers"] == developer]
        reviewed = dev_games[dev_games["num_reviews_total"] > 0]
        counts = reviewed["num_reviews_total"]

        if len(reviewed) > 0:
            weighted_pct = round(
                (reviewed["pct_pos_total"] * counts).sum() / counts.sum(), 1
            )
        else:
            weighted_pct = None

        rows[developer] = {
            "avg_popularity_score": pop["avg_popularity_score"],
            "top100_game_count": int(pop["top100_game_count"]),
            "csv_game_count": len(dev_games),
            "avg_release_gap_years": release_gap(dev_games["release_year"]),
            "reviewed_game_count": len(reviewed),
            "total_reviews": int(counts.sum()),
            "weighted_pct_positive": weighted_pct,
        }

    combined = pd.DataFrame.from_dict(rows, orient="index")
    combined.index.name = "developer"
    return combined


# ---------- Load data ----------
if not os.path.exists(CSV_PATH):
    st.error(
        "steam_games.csv was not found next to this script. Commit it to your "
        "GitHub repo in the same folder as gaming_for_investors.py."
    )
    st.stop()

games = load_games()

try:
    top_games = load_top_games()
except requests.RequestException as err:
    st.error(f"Could not reach SteamSpy: {err}")
    st.stop()

combined = build_tables(top_games, games)

if combined.empty:
    st.warning("No developers had 2 or more games in the SteamSpy top 100.")
    st.stop()

# ---------- Results ----------
tab1, tab2, tab3 = st.tabs(
    ["1. Popularity", "2. Release cadence", "3. Ratings"]
)

with tab1:
    st.subheader("Average popularity score (top 100 games)")
    st.dataframe(
        combined[["top100_game_count", "avg_popularity_score"]]
        .sort_values("avg_popularity_score", ascending=False)
    )

with tab2:
    st.subheader("Average years between releases (fastest first)")
    st.dataframe(
        combined[["csv_game_count", "avg_release_gap_years"]]
        .sort_values("avg_release_gap_years")
    )

with tab3:
    st.subheader("Review-weighted percent positive (best first)")
    st.dataframe(
        combined[["reviewed_game_count", "total_reviews", "weighted_pct_positive"]]
        .sort_values("weighted_pct_positive", ascending=False)
    )

# ---------- Gemini pitches ----------
st.header("Bull and bear pitches")

studio_options = combined.sort_values("avg_popularity_score", ascending=False).index.tolist()
studio = st.selectbox("Choose a studio", studio_options)

if st.button("Generate pitches"):
    api_key = st.secrets["GOOGLE_API_KEY"] if "GOOGLE_API_KEY" in st.secrets else None
    if not api_key:
        st.error(
            "No GOOGLE_API_KEY found. In Streamlit Cloud, open app Settings > Secrets "
            "and add GOOGLE_API_KEY = \"your-key\"."
        )
    else:
        stats = combined.loc[studio]
        gap = stats["avg_release_gap_years"]
        pct = stats["weighted_pct_positive"]
        gap_text = f"{gap} years" if pd.notna(gap) else "not enough data to calculate"
        pct_text = f"{pct}%" if pd.notna(pct) else "not enough data to calculate"

        prompt = f"""You are an equity analyst covering video game studios. Write a bull pitch and a bear pitch
for the game studio "{studio}", using only the data below plus general industry knowledge.

DATA:
- Average popularity score: {stats["avg_popularity_score"]} (scale 0 to 1, based on how each game ranks among the top 100 Steam games,
  where higher is better. It blends peak concurrent players, average playtime, and number of owners.)
- Average time between game releases: {gap_text}
- Review-weighted percent positive: {pct_text} (games with more reviews count for more)
- Total reviews across their games: {int(stats["total_reviews"]):,}
- Number of their games in the top 100: {int(stats["top100_game_count"])}

INSTRUCTIONS:
- BULL PITCH: keep it brief, about one paragraph, arguing why this studio is a strong investment.
- BEAR PITCH: keep it brief, arguing the main risks and weaknesses.
- Refer to the numbers above in your reasoning, and do not invent other statistics.
- Use the headings "Bull Pitch" and "Bear Pitch".
- Use short paragraphs or 3-4 bullet points per pitch, not one long block.
"""

        client = genai.Client(api_key=api_key)
        with st.spinner("Asking Gemini..."):
            response = client.models.generate_content(model=GEMINI_MODEL, contents=prompt)
        st.markdown(response.text)
