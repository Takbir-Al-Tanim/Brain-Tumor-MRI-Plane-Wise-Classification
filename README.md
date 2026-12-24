# Brain Tumor MRI Classification Across Anatomical Planes

![Research](https://img.shields.io/badge/Research-Medical%20Imaging-blue) ![Python](https://img.shields.io/badge/Python-Deep%20Learning-3776AB) ![Models](https://img.shields.io/badge/Models-7-green) ![MRI](https://img.shields.io/badge/MRI-3%20Planes-orange)

**A comparative study of six convolutional neural networks and a Vision Transformer for four-class brain tumor classification.**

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

## Architecture

### Vision Transformer

![ViT architecture](docs/architectures/ViT_Architecture.png)

### ResNet50

![ResNet50 architecture](docs/architectures/ResNet50_Architecture.png)

Additional original architecture figures are available in [docs/architectures](docs/architectures/).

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
