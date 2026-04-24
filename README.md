# Bioinformatics Analysis Pipeline: TP53 Gene Analysis

## 🧬 Project Overview
This project demonstrates a professional-grade bioinformatics workflow for analyzing genetic sequences. Specifically, it fetches the **TP53 (Tumor Protein p53)** mRNA sequence from NCBI, calculates GC content, performs protein translation, and simulates mutation alignments.

## 🛠️ Key Technical Features
- **Automated Data Retrieval:** Uses Biopython's `Entrez` to pull live biological data from NCBI.
- **Sequence Analysis:** Includes GC content calculation and DNA-to-Protein translation.
- **CI/CD Pipeline:** Integrated with **GitHub Actions** to automatically run unit tests (`pytest`) on every code push, ensuring code reliability.
- **Modular Code:** Written using functional programming principles to support scalability and testing.

## 🚀 Skills Showcased
- **Languages:** Python
- **Tools:** Biopython, Matplotlib, PyTest
- **DevOps:** GitHub Actions (CI/CD), Git Version Control
- **Science:** Bioinformatics, Genomics, Mutation Analysis

## 📈 Visualizations
The pipeline generates a sliding-window GC content plot to visualize gene-rich regions across the TP53 transcript.

## ⚙️ How to Run
1. Clone the repo: `git clone https://github.com`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the analysis: `python main.py`
4. Run tests: `pytest`
