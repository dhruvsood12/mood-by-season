import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

sns.set_theme(style="whitegrid", palette="muted", font_scale=1.2)

MONTH_LABELS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

RAW_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")
VISUALS_DIR = os.path.join(os.path.dirname(__file__), "..", "visuals")
INPUT_PATH = os.path.normpath(os.path.join(RAW_DIR, "monthly_averages.csv"))
VISUALS_DIR = os.path.normpath(VISUALS_DIR)

df = pd.read_csv(INPUT_PATH)
months = df["month"].tolist()

# --- 1. Valence line chart ---
fig, ax = plt.subplots(figsize=(10, 5))
sns.lineplot(data=df, x="month", y="valence", marker="o", linewidth=2.5, ax=ax)
ax.set_title("Average Song Valence by Month (2017–2023)", fontsize=15, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Valence (0 = negative, 1 = positive)")
ax.set_xticks(range(1, 13))
ax.set_xticklabels(MONTH_LABELS)
ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))
plt.tight_layout()
plt.savefig(os.path.join(VISUALS_DIR, "valence_by_month.png"), dpi=150)
plt.close()
print("Saved valence_by_month.png")

# --- 2. Energy line chart ---
fig, ax = plt.subplots(figsize=(10, 5))
sns.lineplot(data=df, x="month", y="energy", marker="o", color="tomato", linewidth=2.5, ax=ax)
ax.set_title("Average Song Energy by Month (2017–2023)", fontsize=15, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Energy (0 = low, 1 = high)")
ax.set_xticks(range(1, 13))
ax.set_xticklabels(MONTH_LABELS)
ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))
plt.tight_layout()
plt.savefig(os.path.join(VISUALS_DIR, "energy_by_month.png"), dpi=150)
plt.close()
print("Saved energy_by_month.png")

# --- 3. Dual-axis overlay ---
fig, ax1 = plt.subplots(figsize=(10, 5))
ax2 = ax1.twinx()

sns.lineplot(data=df, x="month", y="valence", marker="o", linewidth=2.5,
             color="steelblue", label="Valence", ax=ax1)
sns.lineplot(data=df, x="month", y="energy", marker="s", linewidth=2.5,
             color="tomato", label="Energy", ax=ax2)

ax1.set_xlabel("Month")
ax1.set_ylabel("Valence", color="steelblue")
ax2.set_ylabel("Energy", color="tomato")
ax1.tick_params(axis="y", labelcolor="steelblue")
ax2.tick_params(axis="y", labelcolor="tomato")
ax1.set_xticks(range(1, 13))
ax1.set_xticklabels(MONTH_LABELS)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper right")
ax2.get_legend().remove()

plt.title("Valence vs Energy by Month (2017–2023)", fontsize=15, fontweight="bold")
plt.tight_layout()
plt.savefig(os.path.join(VISUALS_DIR, "valence_energy_overlay.png"), dpi=150)
plt.close()
print("Saved valence_energy_overlay.png")
