# Titanic Survival Prediction Project

## Overview

This project performs **Exploratory Data Analysis (EDA)** and builds a **Machine Learning model** to predict whether a passenger survived the Titanic disaster. The goal is to understand data patterns and apply a basic classification model using Python.

---

##  Objectives

* Load and explore Titanic dataset
* Perform data cleaning and preprocessing
* Visualize survival patterns using graphs
* Build a machine learning model
* Evaluate model performance

---

## Dataset

The dataset used is the **Titanic dataset** from Seaborn library.

Features include:

* Passenger class (pclass)
* Sex
* Age
* Fare
* Survival status (target variable)

---

## Key Insights from EDA

* Females had a higher survival rate than males
* Passengers in 1st class had better survival chances
* Younger passengers had slightly higher survival probability
* Fare and class are important indicators of survival

---

## Project Structure

```
TITANIC_SURVIVAL_PROJECT/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── eda.ipynb
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── model.py
│  
│
├── outputs/
│   ├── plots/
│   └── results/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/titanic-survival-project.git
cd titanic-survival-project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## How to Run the Project

### Step 1: Run the full pipeline

```bash
python main.py
```

### Step 2: Run EDA notebook

Open:

```
notebooks/eda.ipynb
```

---

## 🧪 Model Used

* Logistic Regression (baseline model)

---

## Results

* Achieved ~75–80% accuracy (approx.)
* Model performance may vary based on preprocessing and feature selection

---

## Libraries Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn

---

## Future Improvements

* Try advanced ML models (Random Forest, XGBoost)
* Feature engineering (family size, title extraction)
* Hyperparameter tuning
* Deploy model using Streamlit

---

## Author

**Danish Kumar**
Aspiring Data Scientist | Python & ML Learner

---

## If you like this project

Give it a on GitHub and feel free to contribute!
