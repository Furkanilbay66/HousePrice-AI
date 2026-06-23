# data_loader.py
import pandas as pd
import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib
import os

def load_data():
    """California Housing veri setini yükler."""
    print("📊 California Housing veri seti yükleniyor...")
    
    # Scikit-learn'den doğrudan yükle (internet gerektirmez)
    housing = fetch_california_housing()
    
    # DataFrame oluştur
    df = pd.DataFrame(housing.data, columns=housing.feature_names)
    df['MedHouseVal'] = housing.target
    
    print(f"✅ {len(df)} ev verisi yüklendi.")
    print(f"   Özellikler: {list(df.columns)}")
    
    return df

def prepare_data(df):
    """Veriyi model için hazırlar."""
    X = df.drop('MedHouseVal', axis=1)
    y = df['MedHouseVal']
    
    # Veriyi böl
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Ölçeklendir
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler

def save_models(model, scaler):
    """Model ve scaler'ı kaydeder."""
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/model.pkl')
    joblib.dump(scaler, 'models/scaler.pkl')
    print("✅ Model ve scaler kaydedildi!")

def load_models():
    """Kaydedilmiş model ve scaler'ı yükler."""
    model = joblib.load('models/model.pkl')
    scaler = joblib.load('models/scaler.pkl')
    return model, scaler

if __name__ == "__main__":
    df = load_data()
    print(f"\n📊 Veri Özeti:")
    print(df.describe())