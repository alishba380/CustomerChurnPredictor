# CustomerChurnPredictor
# Telco Customer Churn Prediction

Predicts whether a customer will churn using the [IBM Telco Customer Churn dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn). Covers the full pipeline: data cleaning, feature encoding, model training, and storing results in a local SQLite database.

---

## Project Structure

```
├── MainFile.py       # Entry point — runs the full pipeline
├── CleanData.py      # Data loading, cleaning, and encoding
├── TrainModel.py     # Logistic regression training and evaluation
├── Database.py       # Saves processed data to SQLite
├── requirements.txt
└── WA_Fn-UseC_-Telco-Customer-Churn.csv   # Dataset
```

---

## How It Works

**1. CleanData.py**
- Loads the CSV and fixes the `TotalCharges` column (stored as string in the raw data, has blank values for new customers)
- Drops `customerID` since it's not useful for prediction
- Encodes binary columns like `Churn`, `Partner`, `PhoneService` as 0/1
- One-hot encodes the remaining categorical columns with `pd.get_dummies`
- Final shape after encoding: 7,043 rows × 31 columns

**2. TrainModel.py**
- Splits data 80/20 into train and test sets (5,634 train / 1,409 test)
- Trains a logistic regression model (max_iter=1000 to ensure convergence)
- Prints accuracy score, confusion matrix, and a full classification report

**3. Database.py**
- Saves the cleaned, encoded dataframe to a local SQLite file (`CustomersChurn.db`)
- Runs a sample query: pulls `TotalCharges` for all churned customers (1,869 rows returned)

---

## Setup

```bash
pip install -r requirements.txt
```

Make sure the CSV file is in the same directory as the scripts, then run:

```bash
python MainFile.py
```

---

## Results

The logistic regression model hits **82% accuracy** on the test set. Precision on the churn class is lower — the dataset is imbalanced (1,869 churned vs 5,174 retained), so the model is naturally better at identifying non-churners.

```
Training samples: 5634
Testing samples:  1409

              precision    recall  f1-score   support

           0       0.86      0.90      0.88      1036
           1       0.69      0.60      0.64       373

    accuracy                           0.82      1409
   macro avg       0.77      0.75      0.76      1409
weighted avg       0.82      0.82      0.82      1409

Confusion Matrix:
[[934 102]
 [149 224]]
```

1,869 churned customers were retrieved from the SQLite database after training.

---

## Dataset

- **Source:** [Kaggle — Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
- **Rows:** 7,043 customers
- **Target column:** `Churn` (Yes/No) — 26.5% churn rate
- **Features:** Demographics, account info, and subscribed services (phone, internet, streaming, etc.)
- **Final feature count after encoding:** 31 columns
