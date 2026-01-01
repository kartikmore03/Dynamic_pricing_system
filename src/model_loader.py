import joblib
import pandas as pd

def load_models():
    gb_model = joblib.load("data/processed/gb_model.pkl")
    xgb_model = joblib.load("data/processed/xgb_model.pkl")
    return gb_model, xgb_model

def load_data():
    return pd.read_csv("data/processed/processed_data.csv")