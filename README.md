# Attribution-Masked Data Augmentation for Enhancer Activity Prediction

Code for the final project of CIS*6060 Bioinformatics, University of Guelph.

The project tests whether protecting attribution-selected positions from mutation improves mutation-based data augmentation for predicting enhancer activity from DNA sequence. A DeepSTARR-style convolutional network is trained on the DeepSTARR STARR-seq dataset (*Drosophila* S2 cells) under four conditions:

| ID | Condition |
|----|-----------|
| C0 | No augmentation |
| C1 | Random mutation |
| C2 | Attribution-masked mutation (top 50 positions protected) |
| C3 | Random-mask control (50 random positions protected) |

Each condition is run with 1%, 10% and 100% of the training data and three seeds (36 runs in total). Models are evaluated with Pearson and Spearman correlation for developmental (Dev) and housekeeping (Hk) activity on the test set.

## Repository contents

```
.
├── README.md
├── CIS6060_BIOINFORMATICS_PROJECT.ipynb     Full pipeline with saved outputs
├── requirements.txt          Package versions
├── results/                  Metrics of all 36 runs and summary tables
└── figures/
    ├── make_figures.py       Draws the result figures used in the report
    ├── pearson_paper.png
    └── gain_over_c0_paper.png
```

## Data

The dataset is not included. Download it from Zenodo (record 5502060, DOI 10.5281/zenodo.5502060) and place the training, validation and test sequence files and activity files in one folder. Set the data folder path in the settings cell at the top of the notebook.

## Environment

- Google Colab, T4 GPU
- Python 3.13.16
- PyTorch 2.14.1 (CUDA 13.0)
- NumPy, pandas, SciPy, matplotlib

## How to run

1. Open the notebook in Google Colab and select a GPU runtime.
2. Set the data folder path in the settings cell.
3. Run all cells in order.

Approximate run time: about 4 hours in total on a Colab T4 GPU (about 3.6 hours of model training across the 36 runs, plus data preparation and attribution scoring). Training time per run depends on early stopping: under 1 minute at 1% of the data, 1 to 2 minutes at 10%, and 9 to 26 minutes at 100%.

## Main result

Training set size had the largest effect on performance. Attribution-masked augmentation did not consistently outperform random augmentation or the random-mask control. See the report for details.

## Reference

de Almeida, B. P., Reiter, F., Pagani, M., and Stark, A. DeepSTARR predicts enhancer activity from DNA sequence and enables the de novo design of synthetic enhancers. *Nature Genetics* 54, 613-624 (2022).

## Author

Balaji Murugan, University of Guelph
