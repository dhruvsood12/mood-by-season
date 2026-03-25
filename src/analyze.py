import os
import pandas as pd

RAW_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")
TRACKS_PATH = os.path.normpath(os.path.join(RAW_DIR, "tracks.csv"))
OUTPUT_PATH = os.path.normpath(os.path.join(RAW_DIR, "monthly_averages.csv"))

print("Loading tracks.csv...")
df = pd.read_csv(TRACKS_PATH)

monthly = (
    df.groupby("month")[["valence", "energy", "tempo", "danceability"]]
    .mean()
    .round(4)
    .reset_index()
)

monthly.to_csv(OUTPUT_PATH, index=False)
print(f"Saved monthly averages to {OUTPUT_PATH}")
print(monthly.to_string(index=False))
