import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# output dirs
TABLE_DIR = Path("paper/tables")
FIG_DIR = Path("paper/figures")
TABLE_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)

# table data
data = [
    ["EasyOCR", "25 images", 24, 1, 1.0097, 1.3657],
    ["TrOCR",   "25 images", 25, 0, 0.9702, 0.9973],
    ["EasyOCR", "60 images", 57, 3, 0.9185, 1.2730],
    ["TrOCR",   "60 images", 60, 0, 0.9698, 1.0139],
]

cols = ["Model", "Dataset Size", "Evaluated", "Skipped", "Avg CER ↓", "Avg WER ↓"]
df = pd.DataFrame(data, columns=cols)

# save csv + md
csv_path = TABLE_DIR / "table_2_size_comparison.csv"
md_path = TABLE_DIR / "table_2_size_comparison.md"
df.to_csv(csv_path, index=False)
df.to_markdown(md_path, index=False)

print("Saved:", csv_path)
print("Saved:", md_path)

# render PNG
fig, ax = plt.subplots(figsize=(10, 2.8))
ax.axis("off")

table = ax.table(
    cellText=df.values,
    colLabels=df.columns,
    loc="center",
    cellLoc="center"
)

table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1, 1.5)

# bold header
for (row, col), cell in table.get_celld().items():
    if row == 0:
        cell.set_text_props(weight="bold")

png_path = FIG_DIR / "table_2_size_comparison.png"
plt.savefig(png_path, bbox_inches="tight", dpi=300)
plt.close()

print("Saved PNG:", png_path)