# Microbiome CRC Analysis

This project explores the differences in gut microbiota composition between healthy individuals and patients diagnosed with colorectal cancer (CRC). Using real-world OTU, taxonomic, and metadata, we perform taxonomic aggregation, compositional data analysis (CLR transformation), distance metrics, and PCA to visualize microbiome patterns.

## Dataset Overview

- **tumorOTU.tsv** – OTU count matrix
- **tumorTax.csv** – taxonomic annotation (Order & Family)
- **tumorMetadata.tsv** – group label (Healthy vs Tumor)

## Methods

- Data cleaning and merging OTU with taxonomy and metadata
- Aggregation by Family and Order
- Normalization and transformation
- Compositional analysis with CLR and Aitchison distance
- Principal Component Analysis and visualization

## Structure

- `data/` – raw input datasets
- `notebooks/` – main Jupyter analysis
- `requirements.txt` – Python dependencies
- `LICENSE` – MIT

## Tools Used

- Python 3.10
- pandas, numpy, seaborn, matplotlib
- scikit-learn for PCA

## Author

**Ruslan Kurmashev**  
MSc Computational Biology, Ireland  
[LinkedIn](https://linkedin.com/in/ruslankurmashev)  
[GitHub](https://github.com/Ruslan-Kurmashev)

## License

MIT License