from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.model import train_model

def run_pipeline():
    df = load_data()
    df = preprocess_data(df)
    accuracy = train_model(df)
    
    print(f"Model Accuracy: {accuracy}")
    
if __name__ == "__main__":
    run_pipeline()
