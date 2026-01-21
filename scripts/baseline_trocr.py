import os
import pandas as pd
from PIL import Image
from jiwer import wer, cer
from transformers import TrOCRProcessor, VisionEncoderDecoderModel
import torch

# ---------- CONFIG ----------
CSV_PATH = r"data/gt_50.csv"
BASE_IMAGE_DIR = r"data/clean_image1"      # ✅ আপনার ছবিগুলো এখানে
OUTPUT_PATH = r"results/baseline_trocr.csv"

IMAGE_COL = "image"
GT_COL = "gt_text"

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# ---------- LOAD ----------
df = pd.read_csv(CSV_PATH)

processor = TrOCRProcessor.from_pretrained("microsoft/trocr-base-handwritten")
model = VisionEncoderDecoderModel.from_pretrained(
    "microsoft/trocr-base-handwritten"
).to(DEVICE)

# ---------- RUN ----------
results = []
skipped_missing = 0
skipped_ocr = 0

for _, row in df.iterrows():
    img_name = str(row[IMAGE_COL]).strip().strip('"').strip("'")  # 1.jpg
    gt_text = str(row[GT_COL]).strip()

    img_path = os.path.normpath(os.path.join(BASE_IMAGE_DIR, img_name))

    if not os.path.exists(img_path):
        skipped_missing += 1
        continue

    try:
        image = Image.open(img_path).convert("RGB")
        pixel_values = processor(images=image, return_tensors="pt").pixel_values.to(DEVICE)
        generated_ids = model.generate(pixel_values)
        pred_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]
    except Exception:
        skipped_ocr += 1
        pred_text = ""

    results.append({
        "image": img_name,
        "image_path": img_path,
        "gt_text": gt_text,
        "trocr_pred": pred_text,
        "cer": cer(gt_text, pred_text),
        "wer": wer(gt_text, pred_text),
    })

# ---------- REPORT ----------
out_df = pd.DataFrame(results)

print("✔️ TrOCR evaluation done")
print("Total rows in gt.csv:", len(df))
print("Images evaluated:", len(out_df))
print("Skipped (missing file):", skipped_missing)
print("Skipped (OCR fail):", skipped_ocr)

if len(out_df) == 0:
    print("\n❌ No images were evaluated.")
    print("👉 Confirm images exist in:", BASE_IMAGE_DIR)
    print("👉 Example expected:", os.path.join(BASE_IMAGE_DIR, "1.jpg"))
    raise SystemExit

print("Average CER:", out_df["cer"].mean())
print("Average WER:", out_df["wer"].mean())

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
out_df.to_csv(OUTPUT_PATH, index=False)
print("Saved to:", OUTPUT_PATH)