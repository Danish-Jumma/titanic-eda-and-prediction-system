import seaborn as sns
import os 

def load_data():
    df = sns.load_dataset("titanic")
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/titanic.csv", index=False)
    print(os.getcwd())
    return df