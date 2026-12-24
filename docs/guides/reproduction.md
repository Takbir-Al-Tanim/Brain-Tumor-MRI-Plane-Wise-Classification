# Reproduction guide

1. Obtain the original dataset under its applicable terms and reproduce the anatomical sorting. Do not mix planes or move test images into training.
2. Use `python scripts/check_dataset.py /path/to/View_Input_Dataset` to verify folders and counts. This does not verify patient-level independence or image integrity.
3. Open the relevant notebook in Colab, select GPU, mount Drive, and update dataset and checkpoint paths. Install missing packages. Exact original package versions are not established.
4. Run training cells before checkpoint-dependent evaluation and visualization cells. Some notebooks contain multiple experimental sections; inspect headings and select the intended experiment.
5. Record software versions, GPU, seed, split manifest, checkpoint and class order. Keep test data held out until final evaluation.
6. Compare outputs against `results/metrics.csv` and `results/roc_auc.csv`. These are thesis-reported values, not guaranteed reproduction targets.

## ResNet50 example
The original notebook uses ImageNet initialization, 224×224 RGB input, balanced class weights, random flip/rotation/zoom/contrast, a global average pooling head, batch normalization, dropout, a 512-unit dense layer and softmax. Head training uses Adam at 0.001 for up to 25 epochs; fine-tuning uses 0.00001 for up to 30 epochs with the last 40 backbone layers eligible for training except batch normalization. Best checkpoint selection monitors validation loss.

## ViT example
The original notebook references `google/vit-base-patch16-224-in21k`, 224-pixel inputs, batch size 8, seed 1 and 20 epochs in its training section. Inspect the original notebook for exact preprocessing and checkpoint loading.
