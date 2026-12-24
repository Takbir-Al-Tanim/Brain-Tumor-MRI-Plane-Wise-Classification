# Brain Tumor MRI Classification Across Anatomical Planes

![Research](https://img.shields.io/badge/Research-Medical%20Imaging-blue) ![Python](https://img.shields.io/badge/Python-Deep%20Learning-3776AB) ![Models](https://img.shields.io/badge/Models-7-green) ![MRI](https://img.shields.io/badge/MRI-3%20Planes-orange)

**A comparative study of six convolutional neural networks and a Vision Transformer for four-class brain tumor classification.**

![Conceptual animated workflow](assets/animation/workflow.gif)

## Overview

MRI images show different anatomical structures depending on their orientation. Instead of treating every image as interchangeable, this research evaluates seven architectures independently on axial, coronal and sagittal images. The goal is to investigate how model choice and anatomical orientation affect classification performance.

The best reported model, ViT, achieved **93.90% axial**, **95.72% coronal**, and **96.91% sagittal** accuracy, with an arithmetic mean of **95.51%**.

## Research workflow

```mermaid
flowchart TD
 A[Brain MRI dataset] --> B[Manual anatomical plane organization]
 B --> C[Axial]
 B --> D[Coronal]
 B --> E[Sagittal]
 C --> F[Train / validation / test per plane]
 D --> F
 E --> F
 F --> G[Six CNN architectures]
 F --> H[Vision Transformer]
 G --> I[Four-class predictions]
 H --> I
 I --> J[Metrics and explainability]
```

## Dataset

The thesis reports 7,200 images in the original combined archive: 5,600 training and 1,600 testing images, with 1,800 per class. The sources are Figshare, SARTAJ and Br35H. The four labels are glioma, meningioma, pituitary tumor and no tumor. The original training pool was used for training and validation; exact post-organization training and validation counts could not be reconciled with the original archive count. The dataset itself is not included.

| Plane | Description |
|---|---|
| Axial | Horizontal cross-section |
| Coronal | Front-to-back anatomical view (divides front and back) |
| Sagittal | Side view (divides left and right) |

See [dataset instructions](dataset/README.md) and [thesis dataset chapter](docs/dataset.tex).

## Models and notebooks

| Notebook | Framework | Input size |
|---|---|---|
| [ResNet50](notebooks/ResNet50.ipynb) | TensorFlow / Keras | 224 × 224 |
| [DenseNet121](notebooks/DenseNet121.ipynb) | TensorFlow / Keras | 224 × 224 |
| [EfficientNetB3](notebooks/EfficientNetB3.ipynb) | TensorFlow / Keras | 300 × 300 |
| [MobileNetV3Large](notebooks/MobileNetV3Large.ipynb) | TensorFlow / Keras | 224 × 224 |
| [InceptionV3](notebooks/InceptionV3.ipynb) | TensorFlow / Keras | 299 × 299 |
| [VGG16](notebooks/VGG16.ipynb) | TensorFlow / Keras | 224 × 224 |
| [ViT](notebooks/ViT.ipynb) | PyTorch / Hugging Face | 224 × 224 |

The CNN notebooks use ImageNet transfer learning, model-specific preprocessing, classification-head training and partial fine-tuning. The supplied CNN training configurations use batch size 32 and up to 25 head-training and 30 fine-tuning epochs. ViT uses PyTorch and Hugging Face; its training section uses 224-pixel inputs, batch size 8 and 20 epochs. Consult each notebook for the exact settings and evaluation dependencies.

## Model architectures

Seven models are evaluated independently across axial, coronal and sagittal MRI planes. The percentages below are thesis-reported mean accuracies, not new experiments.

![Combined architecture overview](docs/architectures/All_Model_Architectures.png)

### ResNet50

Residual connections support feature learning through additive shortcuts. **Mean accuracy: 92.38%.**

![ResNet50 architecture](docs/architectures/ResNet50_Architecture.png)

### DenseNet121

Dense connections concatenate earlier feature maps to encourage feature reuse. **Mean accuracy: 86.06%.**

![DenseNet121 architecture](docs/architectures/DenseNet121_Architecture.png)

### EfficientNetB3

Compound scaling balances network depth, width and input resolution in the backbone family. **Mean accuracy: 86.15%.**

![EfficientNetB3 architecture](docs/architectures/EfficientNetB3.png)

### MobileNetV3Large

Mobile-oriented inverted residual blocks and efficient attention components reduce architectural complexity. **Mean accuracy: 90.31%.**

![MobileNetV3Large architecture](docs/architectures/Mobilenetv3_Architecture.png)

### InceptionV3

Parallel convolutional branches capture features at multiple spatial scales. **Mean accuracy: 91.30%.**

![InceptionV3 architecture](docs/architectures/InceptionV3_Architecture.png)

### VGG16

ImageNet backbone followed by global average pooling, two dense layers and four-class softmax. Figure reconstructed from the supplied notebook. **Mean accuracy: 90.33%.**

![VGG16 architecture](docs/architectures/VGG16_Architecture.png)

### Vision Transformer (ViT)

Patch embeddings and self-attention model relationships across image regions. **Mean accuracy: 95.51%.**

![Vision Transformer (ViT) architecture](docs/architectures/ViT_Architecture.png)

### Additional DenseNet121 figure

![Alternative original DenseNet121 diagram](docs/architectures/DenseNet121_Architecture%20%282%29.png)

Original PDF diagrams are retained where supplied; VGG16 PDF and SVG are newly generated from the notebook.

## Experimental results

| Model | Axial | Coronal | Sagittal | Mean |
|---|---:|---:|---:|---:|
| ResNet50 | 92.43% | 89.60% | 95.10% | 92.38% |
| DenseNet121 | 85.88% | 82.87% | 89.43% | 86.06% |
| EfficientNetB3 | 87.91% | 81.35% | 89.18% | 86.15% |
| MobileNetV3Large | 89.60% | 87.77% | 93.56% | 90.31% |
| InceptionV3 | 89.83% | 90.52% | 93.56% | 91.30% |
| VGG16 | 89.83% | 88.38% | 92.78% | 90.33% |
| ViT | 93.90% | 95.72% | 96.91% | 95.51% |

Values are transcribed from the supplied thesis; means are calculated from the three reported accuracies. They are not newly reproduced experiments. See [accuracy CSV](results/accuracy.csv) and [full thesis results](docs/result.tex). The thesis also reports precision, recall, specificity, F1, ROC-AUC, confusion matrices and explainability analysis.

![Accuracy comparison](results/accuracy.svg)

## Getting started

1. Clone or download this repository.
2. Open the desired notebook in Google Colab and select a GPU runtime.
3. Mount Google Drive using the notebook's existing mount cell.
4. Place the prepared dataset at `/content/drive/MyDrive/Brain Tumor/View_Input_Dataset` or change `DATASET_ROOT` and related paths in every relevant cell.
5. Install missing dependencies as needed (`requirements.txt` lists the principal packages; exact original versions are not recorded here).
6. Run training before evaluation cells that require saved checkpoints. Some visualization cells require additional saved models or image paths; update those paths for your environment.
7. Review the generated metrics, plots and saved models in the output locations specified by the notebook.

For local use, create a virtual environment and run `pip install -r requirements.txt`; replace Colab-specific mount code and paths. GPU/framework compatibility may require environment-specific installation. The notebooks are original research notebooks, not a fully automated training package.

## Repository structure

```text
Brain-Tumor-MRI-Plane-Wise-Classification/
├── notebooks/          # Seven original research notebooks
├── docs/               # Selected thesis chapters and architecture figures
├── dataset/            # Dataset preparation instructions
├── results/            # Reported accuracy CSV and comparison chart
├── requirements.txt    # Main Python dependencies
├── .gitignore
└── README.md
```

## Limitations and future work

- The reported results are from the supplied study and have not been independently reproduced here.
- Dataset and trained weights are not bundled. Some cells depend on original Google Drive assets.
- The exact post-organization train/validation counts remain unresolved in the thesis.
- External clinical validation, patient-level split verification, computational benchmarking and broader generalization studies are important future directions.
- This is a research prototype, not a validated clinical diagnostic system.

## Publication

M. T. A. Tanim, M. A. Sohely, M. R. Rahman, F. Israq, S. T. Bhuiyan, S. Wasi, A. Islam, and S. B. Alam, “Anatomical Plane-Wise Brain Tumor Classification Using CNNs and Vision Transformers,” 2026 IEEE International Conference on Biomedical Engineering, Computer and Information Technology for Health (BECITHCON), Dhaka, Bangladesh, September 4–5, 2026 (presented, as recorded in the thesis).

## Usage and attribution

Please cite the research when using its findings. No new software license is asserted; confirm author permissions and dataset terms before redistribution. Review notebook outputs and thesis excerpts before making the repository public.

## Detailed research gallery

All images below are original thesis figures, not newly generated experimental evidence.

### Class Examples

![class-examples](assets/figures/class-examples.jpg)

### Anatomical Planes

![anatomical-planes](assets/figures/anatomical-planes.jpg)

### Multi Metric Comparison

![multi-metric-comparison](assets/figures/multi-metric-comparison.jpg)

### Confusion Axial

![confusion-axial](assets/figures/confusion-axial.jpg)

### Confusion Coronal

![confusion-coronal](assets/figures/confusion-coronal.jpg)

### Confusion Sagittal

![confusion-sagittal](assets/figures/confusion-sagittal.jpg)

### Roc Axial

![roc-axial](assets/figures/roc-axial.jpg)

### Roc Coronal

![roc-coronal](assets/figures/roc-coronal.jpg)

### Roc Sagittal

![roc-sagittal](assets/figures/roc-sagittal.jpg)

### Vit Predictions

![vit-predictions](assets/figures/vit-predictions.jpg)

### Cnn Gradcam

![cnn-gradcam](assets/figures/cnn-gradcam.jpg)

### Vit Attention Rollout

![vit-attention-rollout](assets/figures/vit-attention-rollout.jpg)

### Explainability Comparison

![explainability-comparison](assets/figures/explainability-comparison.jpg)

## Full quantitative results

All metrics below are percentages except ROC-AUC.

| Plane | Model | Accuracy | Precision | Recall | Specificity | F1 |
|---|---|---:|---:|---:|---:|---:|
| Axial | ResNet50 | 92.43 | 92.44 | 90.51 | 97.36 | 90.67 |
| Axial | DenseNet121 | 85.88 | 83.59 | 83.02 | 95.33 | 81.94 |
| Axial | EfficientNetB3 | 87.91 | 85.90 | 85.56 | 96.05 | 84.48 |
| Axial | MobileNetV3Large | 89.60 | 88.51 | 87.35 | 96.38 | 87.04 |
| Axial | InceptionV3 | 89.83 | 88.77 | 87.81 | 96.39 | 87.72 |
| Axial | VGG16 | 89.83 | 88.77 | 87.79 | 96.53 | 87.19 |
| Axial | ViT | 93.90 | 94.42 | 92.31 | 97.89 | 92.60 |
| Coronal | ResNet50 | 89.60 | 72.47 | 92.13 | 96.36 | 73.84 |
| Coronal | DenseNet121 | 82.87 | 75.65 | 86.92 | 93.61 | 78.54 |
| Coronal | EfficientNetB3 | 81.35 | 67.27 | 85.77 | 93.18 | 69.23 |
| Coronal | MobileNetV3Large | 87.77 | 71.25 | 90.69 | 95.62 | 73.22 |
| Coronal | InceptionV3 | 90.52 | 72.40 | 92.77 | 96.79 | 73.24 |
| Coronal | VGG16 | 88.38 | 75.92 | 91.22 | 95.76 | 78.68 |
| Coronal | ViT | 95.72 | 84.57 | 96.76 | 98.44 | 88.51 |
| Sagittal | ResNet50 | 95.10 | 80.59 | 95.88 | 98.38 | 84.01 |
| Sagittal | DenseNet121 | 89.43 | 76.95 | 82.89 | 96.19 | 79.03 |
| Sagittal | EfficientNetB3 | 89.18 | 75.27 | 90.77 | 96.12 | 78.20 |
| Sagittal | MobileNetV3Large | 93.56 | 78.61 | 94.63 | 97.88 | 81.79 |
| Sagittal | InceptionV3 | 93.56 | 82.67 | 94.80 | 97.82 | 86.60 |
| Sagittal | VGG16 | 92.78 | 77.39 | 93.84 | 97.61 | 80.38 |
| Sagittal | ViT | 96.91 | 84.00 | 97.45 | 99.02 | 87.78 |

[Download metrics CSV](results/metrics.csv) · [ROC-AUC CSV](results/roc_auc.csv)

## Test set distribution

| Plane | Glioma | Meningioma | Pituitary | No tumor | Total |
|---|---:|---:|---:|---:|---:|
| Axial |176|186|127|396|885|
| Coronal |109|105|112|1|327|
| Sagittal |115|109|161|3|388|

The severe no-tumor imbalance in coronal and sagittal views limits interpretation of overall accuracy.

## Reproducibility toolkit

```bash
python scripts/check_dataset.py /path/to/View_Input_Dataset
python scripts/summarize_results.py
python -m unittest discover -s tests
```

These lightweight scripts do not train models. GitHub Actions checks the reported CSV structure and test-set totals on pushes and pull requests. See the [reproduction guide](docs/guides/reproduction.md), [metric interpretation](docs/guides/metrics.md), and [checkpoint notes](models/README.md).

## Extended repository layout

```text
assets/animation/       Conceptual looping workflow
assets/figures/         Original thesis evaluation figures
configs/                Dataset folder specification
dataset/                Setup instructions and test counts
docs/architectures/     Original architecture diagrams
docs/guides/            Reproduction and metrics guides
notebooks/              Seven original notebooks
models/                 Checkpoint instructions
results/                Accuracy, five metrics and ROC-AUC CSVs
scripts/                Dataset checker and results summary
tests/                  Repository data integrity tests
.github/workflows/      Automated checks
```

## Responsible use

This is an academic research repository, not medical advice or a clinical diagnostic product. Review permissions for thesis figures, notebook outputs and dataset samples before public release. No new model training or external validation is claimed.
