import os
import pandas as pd

RAW_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "data", "raw"))
CHARTS_PATH = os.path.join(RAW_DIR, "charts.csv")
TRACKS_PATH = os.path.join(RAW_DIR, "spotify_tracks_extracted", "dataset.csv")
OUTPUT_PATH = os.path.join(RAW_DIR, "tracks.csv")

print("Loading charts.csv...")
charts = pd.read_csv(CHARTS_PATH)

# Filter: Global Top 200, 2017–2023
charts["date"] = pd.to_datetime(charts["date"])
charts = charts[
    (charts["chart"] == "top200") &
    (charts["region"].str.lower() == "global") &
    (charts["date"].dt.year.between(2017, 2023))
].copy()
charts["month"] = charts["date"].dt.month
charts["year"] = charts["date"].dt.year
print(f"Charts rows after filter: {len(charts):,}")

print("Loading spotify_tracks dataset...")
tracks = pd.read_csv(TRACKS_PATH, usecols=["track_name", "artists", "valence", "energy", "tempo", "danceability"])

# Deduplicate — keep first occurrence of each track name
tracks["track_name_lower"] = tracks["track_name"].str.lower().str.strip()
tracks = tracks.drop_duplicates(subset="track_name_lower")

# Prepare charts for join
charts["title_lower"] = charts["title"].str.lower().str.strip()

print("Joining on track name (case-insensitive)...")
merged = charts.merge(
    tracks[["track_name_lower", "track_name", "valence", "energy", "tempo", "danceability"]],
    left_on="title_lower",
    right_on="track_name_lower",
    how="inner"
)

result = merged[["track_name", "artist", "month", "year", "valence", "energy", "tempo", "danceability"]].copy()
result = result.rename(columns={"track_name": "track_name"})

result.to_csv(OUTPUT_PATH, index=False)
print(f"\nMatched {len(result):,} rows out of {len(charts):,} chart entries.")
print(f"Saved to {OUTPUT_PATH}")
