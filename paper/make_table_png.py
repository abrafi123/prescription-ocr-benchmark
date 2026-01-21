import os
import pandas as pd
import matplotlib.pyplot as plt

# ================= CONFIG =================
EASY_PATH = "results/baseline_easyocr.csv"
TROCR_PATH = "results/baseline_trocr.csv"

OUT_DIR_TABLES = "paper/tables"
OUT_DIR_FIGS = "paper/figures"

OUT_CSV = os.path.join(OUT_DIR_TABLES, "summary_table.csv")
OUT_MD  = os.path.join(OUT_DIR_TABLES, "summary_table.md")
OUT_PNG = os.path.join(OUT_DIR_FIGS, "table_1_summary.png")

os.makedirs(OUT_DIR_TABLES, exist_ok=True)
os.makedirs(OUT_DIR_FIGS, exist_ok=True)

# ================= LOGIC =================
def summarize(result_csv: str, model_name: str):
    df = pd.read_csv(result_csv)

    cer_col = "cer" if "cer" in df.columns else ("CER" if "CER" in df.columns else None)
    wer_col = "wer" if "wer" in df.columns else ("WER" if "WER" in df.columns else None)

    # prediction column detection
    pred_col = None
    for c in [
        "pred_text", "easyocr_pred", "trocr_pred", "prediction", "pred",
        "predicted_text", "recognized_text", "output_text"
    ]:
        if c in df.columns:
            pred_col = c
            break

    evaluated = len(df)

    # ---------- SKIPPED LOGIC ----------
    if pred_col is not None:
        pred = (
            df[pred_col]
            .fillna("")
            .astype(str)
            .str.strip()
            .str.lower()
        )

        # empty predictions
        empty_mask = pred.eq("")

        # exact failure tokens
        fail_tokens = {
            "none", "nan", "null", "ocr_fail", "ocr fail", "unreadable", "failed", "fail", "error"
        }
        token_mask = pred.isin(fail_tokens)

        # substring keywords (works for "error: ..." / "failed ..." etc.)
        fail_keywords = ["error", "fail", "ocr_fail", "ocr fail", "unreadable", "cannot", "no text", "empty"]
        keyword_mask = pred.apply(lambda x: any(k in x for k in fail_keywords))

        skipped = int((empty_mask | token_mask | keyword_mask).sum())
    else:
        skipped = 0

    avg_cer = float(df[cer_col].mean()) if cer_col is not None else float("nan")
    avg_wer = float(df[wer_col].mean()) if wer_col is not None else float("nan")

    # DEBUG: কোন কলাম ধরে skip ধরছে দেখাবে
    print(f"[DEBUG] {model_name}: evaluated={evaluated}, skipped={skipped}, pred_col={pred_col}")

    return {
        "Model": model_name,
        "Dataset Size": f"{evaluated} images",
        "Avg CER ↓": round(avg_cer, 4),
        "Avg WER ↓": round(avg_wer, 4),
        "Skipped Images": skipped,
    }

# ================= BUILD TABLE =================
rows = [
    summarize(EASY_PATH, "EasyOCR"),
    summarize(TROCR_PATH, "TrOCR"),
]
out = pd.DataFrame(rows)

# Save CSV
out.to_csv(OUT_CSV, index=False)

# Save Markdown
md = out.to_markdown(index=False)
with open(OUT_MD, "w", encoding="utf-8") as f:
    f.write(md + "\n")

# ================= PNG TABLE =================
fig, ax = plt.subplots(figsize=(10, 2.5))
ax.axis("off")

table = ax.table(
    cellText=out.values,
    colLabels=out.columns,
    cellLoc="center",
    loc="center",
)

table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1, 1.5)

for (row, col), cell in table.get_celld().items():
    if row == 0:
        cell.set_text_props(weight="bold")

plt.tight_layout()
plt.savefig(OUT_PNG, dpi=300, bbox_inches="tight")
plt.close()

print("✅ Saved:", OUT_CSV)
print("✅ Saved:", OUT_MD)
print("✅ Saved:", OUT_PNG)
print("\n--- Preview (Markdown) ---\n")
print(md)