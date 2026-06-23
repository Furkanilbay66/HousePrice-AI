# app.py
from flask import Flask, render_template, request, jsonify, session
import pandas as pd
import numpy as np
import joblib
import os
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Model ve scaler'ı yükle
model = joblib.load('models/model.pkl')
scaler = joblib.load('models/scaler.pkl')

# Özellik isimleri
FEATURES = ['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms', 
            'Population', 'AveOccup', 'Latitude', 'Longitude']

# Özellik açıklamaları
FEATURE_DESCRIPTIONS = {
    'MedInc': 'Bölge Medyan Geliri (on binlerce $)',
    'HouseAge': 'Ev Yaşı (yıl)',
    'AveRooms': 'Ortalama Oda Sayısı',
    'AveBedrms': 'Ortalama Yatak Odası Sayısı',
    'Population': 'Bölge Nüfusu',
    'AveOccup': 'Ortalama Kişi Sayısı',
    'Latitude': 'Enlem (coğrafi konum)',
    'Longitude': 'Boylam (coğrafi konum)'
}

# Özellik varsayılan değerleri
DEFAULT_VALUES = {
    'MedInc': 3.5,
    'HouseAge': 25,
    'AveRooms': 5.0,
    'AveBedrms': 1.0,
    'Population': 1000,
    'AveOccup': 3.0,
    'Latitude': 34.0,
    'Longitude': -118.0
}

# ============================================
# 1. ANA SAYFA
# ============================================
@app.route('/')
def index():
    return render_template('index.html')

# ============================================
# 2. TAHMİN SAYFASI
# ============================================
@app.route('/predict', methods=['GET', 'POST'])
def predict():
    prediction = None
    probability = None
    error = None
    
    if request.method == 'POST':
        try:
            # Form verilerini al
            input_data = {}
            for feature in FEATURES:
                value = request.form.get(feature, DEFAULT_VALUES[feature])
                input_data[feature] = float(value)
            
            # DataFrame oluştur
            df = pd.DataFrame([input_data])
            
            # Ölçeklendir
            scaled = scaler.transform(df)
            
            # Tahmin yap
            pred = model.predict(scaled)[0]
            
            # Gerçek fiyat aralığını hesapla (1-5 arası)
            min_price = 0.5
            max_price = 5.0
            normalized = (pred - min_price) / (max_price - min_price)
            probability = max(0, min(100, normalized * 100))
            
            # Sonucu formatla
            prediction = round(pred * 100000, 0)  # 100 bin $ cinsinden
            
            # Geçmiş kaydet
            if not session.get('history'):
                session['history'] = []
            history = session['history']
            history.append({
                'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
                'input': input_data,
                'prediction': float(prediction)
            })
            if len(history) > 20:
                history = history[-20:]
            session['history'] = history
            
        except Exception as e:
            error = str(e)
    
    return render_template('predict.html', 
                         prediction=prediction,
                         probability=probability,
                         error=error,
                         features=FEATURES,
                         descriptions=FEATURE_DESCRIPTIONS,
                         defaults=DEFAULT_VALUES)

# ============================================
# 3. VERİ ANALİZİ SAYFASI
# ============================================
@app.route('/analysis')
def analysis():
    return render_template('analysis.html')

# ============================================
# 4. MODEL PERFORMANSI SAYFASI
# ============================================
@app.route('/performance')
def performance():
    return render_template('performance.html')

# ============================================
# 5. HAKKINDA SAYFASI
# ============================================
@app.route('/about')
def about():
    return render_template('about.html')

# ============================================
# 6. API ENDPOINT'İ (JSON)
# ============================================
@app.route('/api/predict', methods=['POST'])
def api_predict():
    try:
        data = request.get_json()
        df = pd.DataFrame([data])
        scaled = scaler.transform(df)
        pred = model.predict(scaled)[0]
        return jsonify({
            'success': True,
            'prediction': round(pred * 100000, 0),
            'prediction_med': round(pred, 4)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ============================================
# 7. HEALTH CHECK
# ============================================
@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'model_loaded': True})

# ============================================
# 8. GEÇMİŞ SAYFASI
# ============================================
@app.route('/history')
def history():
    history = session.get('history', [])
    return render_template('history.html', history=history)

if __name__ == '__main__':
    print("=" * 60)
    print("🏠 AKILLI EV FİYAT TAHMİN SİSTEMİ")
    print("=" * 60)
    print(f"📁 Ana Sayfa: http://localhost:5000/")
    print(f"📁 Tahmin: http://localhost:5000/predict")
    print(f"📁 Veri Analizi: http://localhost:5000/analysis")
    print(f"📁 Model Performansı: http://localhost:5000/performance")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)