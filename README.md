# Optimizing IoT DDoS Detection

Hybrid Feature Selection and Ensemble Learning

B.Tech III Year Mini Project, Computer Science & Engineering (CSE-CS)

## About
IoT devices are common targets of Distributed Denial-of-Service (DDoS) attacks. This project classifies IoT network traffic records and shows which features influenced each prediction.

## Status
| Part | Status |
|---|---|
| Data checks and preprocessing | Code prepared |
| XGBoost baseline | Code prepared |
| Streamlit demo app | Code prepared |
| Feature selection (Mutual Information + RFE) | Planned |
| Imbalance handling (class weights / SMOTE) | Planned |
| LightGBM, CatBoost, ensemble, tuning | Planned |

## Dataset
[CICIoT2023](https://www.unb.ca/cic/datasets/iotdataset-2023.html), Canadian Institute for Cybersecurity.

We use a subset of 238,687 rows with 46 features and 34 labels. The baseline groups them into 12 classes: benign, 10 DDoS types and Non-DDoS (HTTP flood and SlowLoris are left out). The dataset is not included in this repository.

## Files
- `iot_ids_xgboost_baseline.ipynb`: data analysis and model training
- `app.py`: Streamlit demo
- `requirements.txt`: Python packages for the app

## How to run
### 1. Train the model (Google Colab)
1. Upload `data.csv` to Google Drive at `MyDrive/iot_project/data.csv`.
2. Open the notebook in Colab and run the cells in order.
3. Download `xgb_baseline.json` and `preprocess.joblib` from `MyDrive/iot_project/models/`.

### 2. Run the app
Place the two downloaded files next to `app.py`, then run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Upload a CSV file with the same feature columns as the dataset.

## Results
To be added after evaluation.

## Limitations
- Works on recorded CSV data, not live network traffic.
- Predicts only the classes it was trained on.
- Uses a subset, so results are not directly comparable with the reference paper.

## Reference
Wahab, S.A. et al. (2025). A Multi-Class Intrusion Detection System for DDoS Attacks in IoT Networks Using Deep Learning and Transformers. *Sensors*, 25(15), 4845. https://doi.org/10.3390/s25154845

## Team
- B. Keerthisree
- K. Lakshmi Harshitha
- B. Vijaya Suhani
- Md. Hazara Sadaff

**Guide:** Mr. M. Ramesh Babu
