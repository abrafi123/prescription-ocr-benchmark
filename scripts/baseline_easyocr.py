import os
import pandas as pd
import easyocr
import cv2
from jiwer import cer, wer
from tqdm import tqdm

# === আপনার প্রজেক্ট structure অনুযায়ী paths ===
IMAGE_DIR = "data/clean_image1"
GT_CSV = "data/gt_50.csv"
OUT_DIR = "results"
OUT_CSV =  "results/baseline_easyocr.csv"

os.makedirs(OUT_DIR, exist_ok=True)

def normalize(text):
    """Simple normalization for fair CER/WER comparison."""
    if pd.isna(text):
        return ""
    text = str(text).lower()
    text = " ".join(text.split())  # newline/tab/multiple spaces -> single space
    return text

# === Load GT CSV ===
df = pd.read_csv(GT_CSV, encoding="utf-8-sig")

# Basic validation
required_cols = {"image", "gt_text"}
if not required_cols.issubset(set(df.columns)):
    raise ValueError(f"gt.csv must have columns {required_cols}, but found: {df.columns.tolist()}")

# === EasyOCR reader ===
reader = easyocr.Reader(['en'], gpu=False)

rows = []
skipped_missing = 0
skipped_unreadable = 0

for _, row in tqdm(df.iterrows(), total=len(df)):
    img_name = str(row["image"]).strip()
    img_path = os.path.join(IMAGE_DIR, img_name)

    # 1) file exists check
    if not os.path.exists(img_path):
        print(f"[SKIP] Image not found: {img_name}")
        skipped_missing += 1
        continue

    # 2) readability check (prevents NoneType shape error)
    img = cv2.imread(img_path)
    if img is None:
        print(f"[SKIP] Image cannot be read (corrupt/unsupported): {img_name}")
        skipped_unreadable += 1
        continue

    # === OCR ===
    try:
        pred_lines = reader.readtext(img_path, detail=0, paragraph=True)
        pred_text = " ".join(pred_lines)
    except Exception as e:
        print(f"[SKIP] OCR failed for {img_name}: {e}")
        skipped_unreadable += 1
        continue

    gt_text = normalize(row["gt_text"])
    pred_text = normalize(pred_text)

    rows.append({
        "image": img_name,
        "cer": cer(gt_text, pred_text),
        "wer": wer(gt_text, pred_text),
        "gt_text": gt_text,
        "pred_text": pred_text
    })

out_df = pd.DataFrame(rows)
out_df.to_csv(OUT_CSV, index=False)

print("\n✅ Baseline evaluation done")
print("Total rows in gt.csv:", len(df))
print("Images evaluated:", len(out_df))
print("Skipped (missing):", skipped_missing)
print("Skipped (unreadable/OCR fail):", skipped_unreadable)

if len(out_df) > 0:
    print("Average CER:", out_df["cer"].mean())
    print("Average WER:", out_df["wer"].mean())
else:
    print("Average CER: N/A (no images evaluated)")
    print("Average WER: N/A (no images evaluated)")

print("Saved to:", OUT_CSV)