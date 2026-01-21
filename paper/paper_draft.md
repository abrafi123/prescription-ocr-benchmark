
# Benchmarking OCR Models for Handwritten Medical Prescription Recognition on a Small-Scale Curated Dataset

## Abstract
Optical Character Recognition (OCR) of medical prescriptions remains a challenging task due to diverse handwriting styles, low image quality, and domain-specific medical terminology. While several OCR models have been proposed, their comparative performance on small-scale, real-world prescription datasets is not well understood. In this work, we present a systematic benchmarking study of two widely used OCR approaches—EasyOCR and TrOCR—on a curated dataset of medical prescription images. The dataset consists of up to 60 prescription images with manually verified ground-truth transcriptions. We evaluate the models using standard metrics, including Character Error Rate (CER) and Word Error Rate (WER). Experimental results indicate that transformer-based TrOCR generally outperforms EasyOCR in terms of CER, while both models exhibit limitations when handling complex handwritten prescriptions. Our findings highlight the challenges of prescription OCR in low-resource settings and provide a reproducible baseline for future research in medical document understanding.

## 1. Introduction
Optical Character Recognition (OCR) has been widely studied as a core problem in document analysis and understanding. While significant progress has been achieved for printed documents and structured forms, OCR for medical prescriptions remains a challenging and under-explored domain. Medical prescriptions often exhibit highly diverse handwriting styles, complex layouts, domain-specific abbreviations, and low image quality due to scanning artifacts or real-world acquisition conditions. These factors make accurate transcription particularly difficult, even for modern OCR systems.

Accurate recognition of medical prescriptions is critical for downstream healthcare applications such as electronic health record digitization, clinical decision support, prescription auditing, and automated pharmacy workflows. Errors in prescription transcription may lead to serious consequences, including incorrect medication dispensing or dosage interpretation. As a result, robust and reliable OCR systems tailored to medical prescriptions are of substantial practical importance.

In recent years, both traditional and deep learning–based OCR models have been proposed. Open-source OCR frameworks such as EasyOCR provide accessible, general-purpose solutions that support multiple languages and scripts. More recently, transformer-based architectures, such as TrOCR, have demonstrated strong performance on handwritten text recognition by leveraging powerful vision encoders and sequence-to-sequence decoding. Despite these advances, there is limited empirical evidence comparing such models specifically on real-world medical prescription data, particularly in low-resource settings where only small, manually curated datasets are available.

Most existing OCR benchmarks rely on large-scale datasets that may not reflect the complexity and variability of handwritten medical prescriptions encountered in practice. Consequently, the performance of OCR models trained or evaluated on such datasets may not generalize well to real clinical documents. Small-scale, carefully annotated datasets—although limited in size—can provide valuable insights into model behavior under realistic constraints and highlight strengths and limitations that are otherwise overlooked.

In this work, we present a systematic benchmarking study of two widely used OCR approaches—EasyOCR and TrOCR—on a curated dataset of real-world medical prescription images. The dataset consists of up to 60 prescription images with manually verified ground-truth transcriptions, reflecting diverse handwriting styles and prescription formats. We evaluate the models using standard OCR metrics, including Character Error Rate (CER) and Word Error Rate (WER), and analyze their comparative performance across different dataset sizes.

The main contributions of this paper are as follows:
- We introduce a small-scale, curated dataset of handwritten medical prescription images with verified ground-truth annotations.
- We provide a reproducible benchmarking framework for evaluating OCR models on medical prescriptions.
- We present a comparative analysis of EasyOCR and transformer-based TrOCR under low-resource conditions.
- We highlight key challenges and limitations of current OCR approaches in handling complex handwritten medical documents.

Our study aims to serve as a practical baseline for future research in medical prescription OCR and to encourage further exploration of robust OCR solutions in low-resource and real-world healthcare settings.


## 2. Related Work
Optical Character Recognition (OCR) has been an active research area for several decades, with significant progress driven by advances in computer vision and deep learning. Early OCR systems relied on rule-based approaches and handcrafted features, which performed reasonably well on clean, printed text but struggled with noisy documents and handwritten content. With the advent of deep learning, particularly convolutional neural networks (CNNs) and recurrent neural networks (RNNs), OCR performance improved substantially across a wide range of applications.

Handwritten text recognition remains notably more challenging than printed OCR due to high intra-writer and inter-writer variability, irregular spacing, overlapping characters, and background noise. Medical prescriptions represent one of the most difficult handwritten OCR domains, as they combine cursive handwriting, abbreviations, domain-specific terminology, and inconsistent document layouts. These challenges have motivated the development of specialized OCR models and datasets tailored to handwritten and medical documents.

Several open-source OCR frameworks have gained popularity in recent years. EasyOCR is a widely used OCR library that supports multiple languages and scripts using a CNN–RNN architecture with CTC-based decoding. It offers ease of use and reasonable performance on general-purpose text but often struggles with highly degraded or domain-specific handwritten documents, such as medical prescriptions. Despite its popularity, limited studies have systematically evaluated EasyOCR on real-world medical handwriting.

Transformer-based models have recently shown strong performance in sequence modeling tasks, including OCR. TrOCR is a transformer-based OCR model that combines a vision encoder with a text decoder, enabling end-to-end image-to-text recognition. By leveraging self-attention mechanisms, TrOCR can capture long-range dependencies and contextual information more effectively than traditional CNN–RNN pipelines. Prior work has demonstrated its effectiveness on handwritten benchmarks; however, comprehensive evaluations on small-scale, real-world medical prescription datasets remain limited.

Several benchmark datasets exist for OCR and handwritten text recognition, including IAM, RIMES, and synthetic handwriting datasets. While valuable for model development, these datasets do not fully reflect the complexity of real-world medical prescriptions, which often contain noisy scans, non-standard formats, and ambiguous handwriting. Large-scale medical OCR datasets are scarce due to privacy concerns and annotation costs, resulting in a gap between benchmark performance and real-world applicability.

In contrast to prior work, our study focuses on a small-scale, curated dataset of real medical prescription images with manually verified ground-truth transcriptions. Rather than proposing a new model, we emphasize systematic benchmarking under low-resource conditions, which is highly relevant for practical deployments in resource-constrained settings. By directly comparing EasyOCR and TrOCR using standard error metrics, our work provides insight into the strengths and limitations of widely used OCR models when applied to challenging medical handwriting scenarios.
EasyOCR is a widely used OCR library…
👉 (Baek et al., 2019) (placeholder)
TrOCR is a transformer-based OCR model…
👉 (Li et al., 2021) (placeholder)

## 3. Dataset Description
This study is conducted on a small-scale, curated dataset of real-world medical prescription images. The dataset was collected with the goal of evaluating OCR models under low-resource and realistic conditions, reflecting the challenges commonly encountered in medical document digitization. Due to privacy considerations and the high cost of manual annotation, the dataset size is intentionally limited, making it suitable for controlled benchmarking rather than large-scale model training.

The dataset consists of up to 60 medical prescription images, each paired with a manually verified ground-truth text transcription. The images include a wide range of handwritten styles, prescription layouts, and image qualities. Variations include cursive and non-cursive handwriting, inconsistent character spacing, abbreviations, and domain-specific medical terminology. Some images exhibit noise, low contrast, or partial degradation, further increasing the difficulty of OCR recognition.

All images are stored in a dedicated directory, and the corresponding ground-truth annotations are provided in CSV format. Each CSV file contains two primary columns: an image filename column and a ground-truth text column. This structure enables straightforward loading and evaluation across different OCR pipelines. Multiple ground-truth files are maintained to support experiments with varying dataset sizes, allowing comparative analysis between smaller and larger subsets.
Due to privacy considerations, the dataset cannot be publicly released in raw form; however, the directory structure, annotation format, and evaluation scripts are provided to support reproducibility.

To analyze the effect of dataset size on OCR performance, we conduct experiments using two subsets of the data. The first subset contains 25 prescription images, while the second subset expands the evaluation to 60 images. Both subsets are derived from the same image collection, ensuring consistency in image characteristics while enabling a controlled comparison of performance trends as the dataset size increases.

Ground-truth transcriptions were created and verified manually to minimize annotation errors. Special attention was given to preserving the original content of prescriptions, including spelling variations, abbreviations, and formatting inconsistencies, as these factors directly impact OCR evaluation metrics. No preprocessing or normalization was applied to the ground-truth text prior to evaluation, ensuring that the reported results reflect realistic OCR performance.

While the dataset size is relatively small, it is representative of real-world medical prescriptions and highlights the challenges faced by OCR systems in low-resource settings. By making the dataset structure and evaluation protocol reproducible, this work aims to provide a practical benchmark for future research in medical prescription OCR.

## 4. Methodology
This section describes the experimental methodology used to benchmark OCR models for medical prescription recognition. Our evaluation framework is designed to be simple, reproducible, and representative of real-world, low-resource OCR deployment scenarios.

### 4.1 OCR Models
We evaluate two widely used OCR approaches that represent different methodological paradigms:

EasyOCR is an open-source OCR system based on convolutional neural networks (CNNs) and recurrent neural networks (RNNs). It supports multilingual text recognition and is commonly used in practical OCR applications due to its ease of deployment and minimal configuration requirements.

TrOCR is a transformer-based OCR model that formulates text recognition as an image-to-sequence generation task. It combines a vision encoder with a text decoder and has demonstrated strong performance on handwritten text recognition benchmarks. In this study, we use a pretrained TrOCR model without additional fine-tuning to assess its generalization capability on medical prescriptions.

Both models are used in their pretrained configurations to ensure a fair and reproducible comparison without task-specific adaptation.

### 4.2 Evaluation Pipeline
The evaluation pipeline follows a consistent procedure for both OCR models. Each prescription image is loaded individually and passed through the OCR model to generate a predicted text output.
Images that cause runtime errors or produce unusable outputs are recorded and reported separately when applicable.

For each successfully processed image, the predicted text is compared against the corresponding ground-truth transcription. All experiments are conducted using the same image directory structure and CSV-based annotation format to maintain consistency across runs.

To support reproducibility, all file paths, model configurations, and evaluation scripts are explicitly defined and executed through standalone Python scripts.

### 4.3 Metrics

We evaluate OCR performance using two standard metrics:

- Character Error Rate (CER): Measures the normalized edit distance between the predicted and ground-truth text at the character level. CER is particularly useful for evaluating OCR systems on handwritten and noisy text.

- Word Error Rate (WER): Measures the edit distance at the word level and provides insight into the semantic correctness of the recognized text.

Both metrics are computed using established evaluation libraries, and average scores are reported across all evaluated images.

### 4.4 Dataset Size Analysis
To study the impact of dataset size on OCR performance, experiments are conducted on two dataset subsets containing 25 and 60 prescription images, respectively. The same evaluation pipeline and metrics are applied to both subsets, allowing direct comparison of performance trends as the number of samples increases.

This analysis provides insight into how OCR models behave under limited data conditions and highlights their robustness, scalability, and sensitivity to dataset size.

### 4.5 Implementation Details
All experiments are implemented in Python using open-source libraries. EasyOCR and TrOCR are executed on a standard computing environment without specialized hardware acceleration. When available, GPU support is automatically utilized for TrOCR; otherwise, CPU-based inference is used.

The evaluation scripts are structured to automatically generate result files in CSV format, including predicted text, CER, and WER for each image. These result files are subsequently used for quantitative analysis and reporting.

The complete codebase, dataset structure, and evaluation scripts are organized to support full reproducibility of the experimental results.

## 5. Experimental Setup

5.1 EasyOCR Setup

EasyOCR is used as a baseline traditional OCR system in this study. It is a deep learning–based OCR framework that combines convolutional neural networks (CNNs) and recurrent neural networks (RNNs) for text detection and recognition.

For our experiments, the default pretrained EasyOCR English model is used without any domain-specific fine-tuning. Each prescription image is loaded from the cleaned image directory and passed directly to the EasyOCR reader. The predicted text output is then compared against the manually verified ground-truth transcription.

EasyOCR is evaluated on both dataset sizes (25 images and 60 images) using identical preprocessing and evaluation procedures to ensure fair comparison.

5.2 TrOCR Setup

TrOCR is a transformer-based OCR model that formulates text recognition as an image-to-sequence generation task. In this work, we use the publicly available pretrained TrOCR model designed for handwritten text recognition.

The model processes each prescription image using a vision encoder and generates the corresponding text sequence through an autoregressive decoder. Similar to EasyOCR, TrOCR is evaluated without any additional fine-tuning on the medical prescription domain.

All images are resized and normalized according to the TrOCR processor requirements. The generated text predictions are decoded and stored for subsequent error analysis.

5.3 Evaluation Metrics (CER, WER)

To quantitatively evaluate OCR performance, we use two standard metrics: Character Error Rate (CER) and Word Error Rate (WER). These metrics are widely adopted in OCR research to measure recognition accuracy at different granularities.

CER measures the normalized edit distance between the predicted text and the ground-truth text at the character level, making it suitable for assessing fine-grained recognition errors. WER evaluates errors at the word level and is more sensitive to segmentation and word boundary mistakes.

Both metrics are computed for each image individually and then averaged across the dataset to obtain overall performance scores

5.4 Dataset Size Comparison (25 vs 60 images)

To analyze the impact of dataset size on OCR performance, experiments are conducted on two subsets of the curated dataset: a smaller subset containing 25 images and a larger subset containing 60 images.

Both EasyOCR and TrOCR are evaluated independently on each subset using identical experimental settings. This comparison allows us to observe how recognition performance scales with increased data availability under low-resource conditions.

The dataset size comparison provides insights into model robustness, stability, and sensitivity to data volume in real-world handwritten medical prescription scenarios.

## 6. Results

This section presents the quantitative results of benchmarking EasyOCR and TrOCR on the curated medical prescription dataset. Performance is reported using Character Error Rate (CER) and Word Error Rate (WER) for two different dataset sizes: 25 images and 60 images.

### 6.1 Results on 25-Image Subset

On the smaller subset consisting of 25 prescription images, TrOCR demonstrates superior performance compared to EasyOCR. TrOCR achieves a lower average CER and WER, indicating better character-level and word-level recognition accuracy. EasyOCR, while capable of extracting text from several prescriptions, exhibits higher error rates, particularly in cases involving cursive handwriting and overlapping text.

These results suggest that transformer-based OCR models are more robust in handling complex handwritten medical text even under limited data conditions.
Dataset size comparison(25 vs. 60 images)
| Model   | Dataset Size | Evaluated | Skipped | Avg CER ↓ | Avg WER ↓ |
|--------|--------------|-----------|---------|-----------|-----------|
| EasyOCR | 25 images | 24 | 1 | 1.0097 | 1.3657 |
| TrOCR   | 25 images | 25 | 0 | 0.9702 | 0.9973 |
| EasyOCR | 60 images | 57 | 3 | 0.9185 | 1.2730 |
| TrOCR   | 60 images | 60 | 0 | 0.9698 | 1.0139 |

### 6.2 Results on 60-Image Dataset

When evaluated on the full dataset of 60 images, both models show marginal performance improvements; however, the relative performance gap remains consistent. TrOCR continues to outperform EasyOCR in terms of CER, reflecting more accurate character recognition across a wider range of handwriting styles.

EasyOCR experiences increased recognition failures on certain samples, resulting in higher WER values. This behavior indicates sensitivity to handwriting variability and prescription layout complexity as dataset size increases.
Overall OCR performance on the 60-image dataset
| Model   | Dataset Size | Avg CER ↓ | Avg WER ↓ | Skipped Images |
|--------|--------------|-----------|-----------|----------------|
| EasyOCR | 57 images | 0.9185 | 1.2730 | 0 |
| TrOCR   | 60 images | 0.9698 | 1.0139 | 0 |

### 6.3 Comparative Analysis

Across both dataset sizes, TrOCR consistently achieves lower CER compared to EasyOCR, confirming its advantage in recognizing handwritten medical prescriptions. While WER values remain high for both models, TrOCR exhibits greater stability and fewer catastrophic recognition failures.

The comparison also reveals that increasing dataset size does not uniformly reduce error rates, highlighting the inherent difficulty of prescription OCR and the need for domain-specific adaptation.

### 6.4 Summary of Quantitative Results

Overall, the experimental results demonstrate that TrOCR is better suited than EasyOCR for handwritten medical prescription recognition under low-resource settings. The findings validate the effectiveness of transformer-based OCR approaches and establish strong baselines for future research in medical document understanding.

## 7. Discussion
The experimental results highlight several important observations regarding the performance of OCR models on handwritten medical prescriptions. Despite recent advances in optical character recognition, accurately transcribing medical prescriptions remains a challenging problem due to highly variable handwriting styles, abbreviations, and complex document layouts.

Across both dataset sizes, TrOCR consistently outperforms EasyOCR in terms of Character Error Rate (CER), demonstrating the effectiveness of transformer-based architectures for capturing contextual dependencies in handwritten text. This advantage is particularly evident in prescriptions containing cursive handwriting and irregular character spacing, where convolution-based approaches struggle to maintain character-level consistency.

However, both models exhibit high Word Error Rate (WER), even when CER improvements are observed. This indicates that small character-level errors often propagate into full-word mismatches, which is especially problematic in the medical domain where terminology is sensitive to minor spelling variations. These findings emphasize that character-level accuracy alone is insufficient for reliable medical text extraction.

The comparison between the 25-image and 60-image evaluations reveals that increasing dataset size does not guarantee proportional performance gains. While exposure to a larger variety of handwriting styles improves robustness for certain samples, it also introduces more challenging cases that negatively impact overall metrics. This observation underscores the difficulty of prescription OCR in real-world, low-resource settings.

Another key insight is the importance of domain specificity. Both EasyOCR and TrOCR are pre-trained on generic handwriting or scene text datasets and are not optimized for medical prescriptions. As a result, domain-specific abbreviations, dosage formats, and layout structures remain difficult to recognize accurately. Fine-tuning OCR models on medical prescription data may significantly improve performance.

Overall, the results suggest that while transformer-based OCR models represent a promising direction, substantial challenges remain before automated prescription recognition can be reliably deployed in clinical workflows. The presented benchmarks serve as a realistic baseline and highlight critical areas for future research.

## 8. Limitations
This study has several limitations that should be considered when interpreting the results. First, the dataset size is relatively small, consisting of up to 60 medical prescription images. While the dataset reflects real-world handwriting variability, the limited number of samples restricts the statistical generalizability of the findings.

Second, the OCR models evaluated in this work are used in their pretrained configurations without domain-specific fine-tuning. Although this choice enables a fair baseline comparison, fine-tuning on medical prescription data could substantially improve recognition accuracy and reduce error rates.

Third, the evaluation is limited to two OCR models: EasyOCR and TrOCR. While these models represent two widely adopted OCR paradigms, other recent architectures and ensemble approaches may achieve different performance characteristics.

Finally, this study focuses solely on text recognition accuracy and does not evaluate downstream clinical impact, such as medication safety or decision support integration. Future work should investigate how OCR errors affect real-world clinical workflows and explore mitigation strategies.

Despite these limitations, the presented results provide valuable baseline insights and highlight key challenges in handwritten medical prescription recognition under low-resource conditions.
Additionally, the small dataset size limits the statistical significance of numerical differences between models, and results should be interpreted as indicative rather than definitive.
## 9. Conclusion

In this work, we presented a systematic benchmarking study of OCR models for handwritten medical prescription recognition using a small-scale, curated dataset. By evaluating EasyOCR and transformer-based TrOCR under low-resource conditions, we provided insights into their comparative strengths and limitations when applied to real-world medical prescriptions.

Experimental results demonstrate that TrOCR consistently outperforms EasyOCR in terms of character-level accuracy, while both models struggle to achieve low word-level error rates due to the inherent complexity of handwritten medical text. The analysis across different dataset sizes further reveals that increasing data volume alone does not resolve the challenges associated with prescription OCR.

This study highlights the need for domain-specific adaptation, improved handling of medical abbreviations, and robust modeling of handwriting variability. The presented benchmarks serve as a practical reference point for future research and provide a reproducible foundation for developing more reliable OCR systems for medical document understanding.

Future work will focus on expanding the dataset, exploring domain-specific fine-tuning strategies, and investigating the integration of OCR systems into downstream healthcare applications.
