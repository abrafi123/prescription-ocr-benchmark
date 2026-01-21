# Prescription OCR Benchmark

This repository contains a benchmarking study of OCR models (EasyOCR and TrOCR)
on a small-scale curated dataset of handwritten medical prescriptions.

## Paper
Benchmarking OCR Models for Handwritten Medical Prescription Recognition on a Small-Scale Curated Dataset

The paper presents a systematic comparison of EasyOCR and transformer-based TrOCR
using Character Error Rate (CER) and Word Error Rate (WER) under low-resource conditions.

## Repository Structure
- paper/ : manuscript draft, tables, and figures
- paper/tables/ : summary tables (Markdown/CSV)
- paper/figures/ : camera-ready figures (PNG)
- results/ : raw OCR outputs and evaluation CSVs
- scripts/ : evaluation and table-generation scripts

## Dataset
The dataset consists of up to 60 handwritten medical prescription images with
manually verified ground-truth transcriptions. Due to privacy considerations,
raw images are not publicly released; however, the dataset structure and
annotation format are provided for reproducibility.

## Reproducibility
All results reported in the paper can be reproduced using the provided scripts
and CSV files. No model fine-tuning is performed; all OCR models are evaluated
in their pretrained configurations.

## License
This project is released for research and academic use.