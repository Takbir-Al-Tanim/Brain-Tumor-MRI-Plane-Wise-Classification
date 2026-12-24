# Evaluation and interpretation

Accuracy is the fraction of correct predictions. Precision is TP/(TP+FP), recall is TP/(TP+FN), specificity is TN/(TN+FP), and F1 is the harmonic mean of precision and recall. ROC-AUC measures ranking performance across thresholds. Multiclass aggregation conventions matter: consult the original notebooks and thesis for the exact reported implementation.

The test set has only one coronal and three sagittal no-tumor images. Overall accuracy can hide weak performance on rare classes. The confusion matrices and class-wise metrics should therefore be examined alongside accuracy. Confidence is not necessarily calibrated probability. Grad-CAM and attention rollout are qualitative explanations, not proof of clinical reasoning or tumor localization.

The reported ViT mean accuracy is an unweighted mean across planes, not a pooled patient-level accuracy. No external clinical validation is established.
