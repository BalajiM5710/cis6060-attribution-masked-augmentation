# Attribution-Masked Data Augmentation for Enhancer Activity Prediction

Code for the final project of **CIS\*6060 Bioinformatics**, University of Guelph.

The project tests whether protecting attribution-selected positions from mutation improves mutation-based data augmentation for predicting enhancer activity from DNA sequence. A DeepSTARR-style convolutional network is trained on the DeepSTARR STARR-seq dataset (*Drosophila* S2 cells).

## Experimental design

| ID | Condition |
|----|-----------|
| C0 | No augmentation |
| C1 | Random mutation |
| C2 | Attribution-masked mutation (top 50 positions protected) |
| C3 | Random-mask control (50 random positions protected) |

Each condition is run with 1%, 10% and 100% of the training data and three seeds, for **36 runs** in total. Models are evaluated on the test set with Pearson and Spearman correlation for developmental (Dev) and housekeeping (Hk) activity.

## Main result

Training set size had the largest effect on performance. Attribution-masked augmentation did not consistently outperform random augmentation or the random-mask control. See the report for details.

## Repository contents

```
.
├── README.md
├── CIS6060_BIOINFORMATICS_PROJECT.ipynb   # Full pipeline with saved outputs
├── requirements.txt                       # Package versions
├── results/                               # Metrics of all 36 runs and summary tables
└── figures/
    ├── make_figures.py                     # Generates the result figures from final metrics
    ├── pearson_paper.png
    └── gain_over_c0_paper.png
```

## Data

The dataset is not included in this repository.

1. Download it from Zenodo: record 5502060, DOI [10.5281/zenodo.5502060](https://doi.org/10.5281/zenodo.5502060).
2. Place the training, validation and test sequence files and activity files in one folder:

```
Sequences_Train.fa    Sequences_activity_Train.txt
Sequences_Val.fa      Sequences_activity_Val.txt
Sequences_Test.fa     Sequences_activity_Test.txt
```

## Environment

| Component | Version |
|-----------|---------|
| Hardware | Google Colab, T4 GPU |
| Python | 3.13.16 |
| PyTorch | 2.14.1 (CUDA 13.0) |
| NumPy | 2.4.6 |
| pandas | 2.2.3 |
| SciPy | 1.16.3 |
| Matplotlib | 3.10.0 |

## How to run

1. Open the notebook in Google Colab and select a GPU runtime.
2. Set the data folder path (`base_dir`). The default is `/content/drive/MyDrive/CIS6060_data`. Some later cells set it again, so update every occurrence.
3. Run all cells in order.

To redraw the result figures:

```bash
cd figures
python make_figures.py
```

## Run time

About 4 hours in total on a Colab T4 GPU: about 3.6 hours of model training across the 36 runs, plus data preparation and attribution scoring. Training time per run depends on early stopping.

| Training data | Time per run |
|---------------|--------------|
| 1% | Under 1 minute |
| 10% | 1 to 2 minutes |
| 100% | 9 to 26 minutes |

## Reference

de Almeida, B. P., Reiter, F., Pagani, M., and Stark, A. (2022). DeepSTARR predicts enhancer activity from DNA sequence and enables the de novo design of synthetic enhancers. *Nature Genetics*, 54, 613-624. [doi:10.1038/s41588-022-01048-5](https://doi.org/10.1038/s41588-022-01048-5)

## Author

Balaji Murugan, University of Guelph
