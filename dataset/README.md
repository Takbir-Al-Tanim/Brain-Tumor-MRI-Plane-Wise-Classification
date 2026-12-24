# Dataset setup

The thesis describes a combined Figshare, SARTAJ and Br35H archive of 7,200 images. Data are not redistributed here. Obtain the original sources and confirm permissions. Anatomical plane sorting must be reproduced separately; the exact post-sorting train/validation counts are unresolved.

Expected directory layout (case-sensitive):

```text
View_Input_Dataset/
  Train/
    Axial/
      glioma/
      meningioma/
      notumor/
      pituitary/
    Coronal/  # same four classes
    Sagittal/ # same four classes
  Validation/ # same three planes and classes
  Testing/    # same three planes and classes
```

Run `python scripts/check_dataset.py /path/to/View_Input_Dataset` from the repository root. See `test_distribution.csv` for thesis-reported test counts. Do not treat folder validation as proof of patient-level separation.
