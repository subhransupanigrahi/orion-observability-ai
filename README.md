# Orion Observability AI
**AI-driven warehouse observability and proactive incident detection**

Capstone prototype for exploratory data analysis (EDA) and baseline machine learning. The starter dataset is synthetic and for learning only.

## Research question
Can machine learning identify abnormal warehouse system behaviour and predict potential operational incidents using system and application telemetry?

## Objectives
1. Explore WMS, integration, message-queue, RF and batch-service telemetry.
2. Check missing values, duplicates, distributions, relationships and outliers.
3. Engineer operational indicators.
4. Train and evaluate a baseline Random Forest classifier.
5. Document findings, limitations and next steps.

## Repository structure
- `data/raw/`: generated/source data (do not commit confidential data)
- `notebooks/01_initial_eda.ipynb`: EDA and baseline model
- `src/generate_synthetic_data.py`: reproducible synthetic data generator
- `reports/figures/`: exported plots

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/generate_synthetic_data.py
jupyter lab
```
Run `notebooks/01_initial_eda.ipynb` from top to bottom.

## Dataset
Synthetic timestamped telemetry includes CPU, memory, response latency, error rate, queue depth, inventory-sync delay, service and a binary incident label. The incident label is generated using transparent threshold rules plus noise. It is not a real-world ground truth.

## Initial results
Complete this section after running the notebook. Do not report placeholder or expected scores as measured results.
- Dataset size:
- Missing values / duplicates:
- Key EDA findings:
- Baseline metrics:
- Limitations:

## Evaluation
The notebook reports accuracy, precision, recall, F1-score, confusion matrix and ROC-AUC where applicable. Because the label is synthetic, strong performance only shows that the model learned those synthetic rules; it does not prove real operational incident prediction capability.

## Next steps
1. Replace or validate synthetic data using an approved dataset.
2. Validate incident definitions with subject-matter experts.
3. Compare additional models and thresholds.
4. Add time-aware validation and external validation.
5. Summarize findings for technical and non-technical audiences.

Choose and add a license before distributing this repository.
