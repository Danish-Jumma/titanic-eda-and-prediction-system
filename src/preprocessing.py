# Clean Data

import pandas as pd
import os

def preprocess_data(df: pd.DataFrame):
    # Fill age if not filled
    df['age'] = df['age'].fillna(df['age'].mean())
    # Fill fare if not filled
    df['fare'] = df['fare'].fillna(df['fare'].mean())
    
    drop_cols = [
        'embarked', 'class', 'who', 'adult_male',
        'deck', 'embark_town', 'alive', 'alone'
    ]
    df = df.drop(columns=drop_cols)
    
    
    # convert male and female into numbers
    df['sex'] = df['sex'].map({
        'male': 0,
        'female': 1
    })
    
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/clean/cleaned_titanic.csv", index=False)
    
    return df