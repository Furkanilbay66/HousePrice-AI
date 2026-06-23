# model.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import os

from data_loader import load_data, prepare_data, save_models

print("=" * 60)
print("🏠 AKILLI EV FİYAT TAHMİN SİSTEMİ - MODEL EĞİTİMİ")
print("=" * 60)

# 1. Veriyi yükle
df = load_data()

# 2. Veriyi hazırla
X_train, X_test, y_train, y_test, scaler = prepare_data(df)

# 3. Model eğit - Random Forest
print("\n🌲 Random Forest modeli eğitiliyor...")
rf_model = RandomForestRegressor(
    n_estimators=100,
    max_depth=10,
    min_samples_split=5,
    random_state=42,
    n_jobs=-1
)
rf_model.fit(X_train, y_train)

# 4. Tahmin ve değerlendirme
y_pred = rf_model.predict(X_test)
r2 = r2_score(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)

print(f"\n📈 Random Forest Performansı:")
print(f"   R²: {r2:.4f}")
print(f"   MSE: {mse:.2f}")

# 5. Linear Regression ile karşılaştır
print("\n📈 Linear Regression ile karşılaştırma...")
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)
lr_pred = lr_model.predict(X_test)
lr_r2 = r2_score(y_test, lr_pred)
lr_mse = mean_squared_error(y_test, lr_pred)

print(f"   Linear Regression R²: {lr_r2:.4f}")
print(f"   Random Forest R²:     {r2:.4f}")

# 6. Özellik önemi
feature_names = ['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms', 
                 'Population', 'AveOccup', 'Latitude', 'Longitude']

importance = pd.DataFrame({
    'Özellik': feature_names,
    'Önem': rf_model.feature_importances_
}).sort_values('Önem', ascending=False)

print("\n📊 Özellik Önemi:")
for i, row in importance.iterrows():
    print(f"   {row['Özellik']:12s}: {row['Önem']*100:.2f}%")

# 7. Grafikler oluştur
os.makedirs('static/images', exist_ok=True)

# Gerçek vs Tahmin
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred, alpha=0.5, color='steelblue')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Gerçek Fiyat')
plt.ylabel('Tahmin Edilen Fiyat')
plt.title(f'Gerçek vs Tahmin Edilen Fiyat\nR² = {r2:.4f}')
plt.tight_layout()
plt.savefig('static/images/prediction_scatter.png', dpi=150)
plt.close()
print("📊 Grafik kaydedildi: prediction_scatter.png")

# Özellik önemi grafiği
plt.figure(figsize=(10, 6))
plt.barh(importance['Özellik'], importance['Önem'], color='coral')
plt.xlabel('Önem Skoru')
plt.title('Özellik Önemi (Random Forest)')
plt.tight_layout()
plt.savefig('static/images/feature_importance.png', dpi=150)
plt.close()
print("📊 Grafik kaydedildi: feature_importance.png")

# Korelasyon ısı haritası
plt.figure(figsize=(12, 10))
corr = df.corr()
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='coolwarm', 
            center=0, square=True, linewidths=0.5)
plt.title('Özellik Korelasyon Haritası')
plt.tight_layout()
plt.savefig('static/images/correlation_heatmap.png', dpi=150)
plt.close()
print("📊 Grafik kaydedildi: correlation_heatmap.png")

# 8. Modeli kaydet
save_models(rf_model, scaler)

print("\n" + "=" * 60)
print("✅ Model eğitimi tamamlandı!")
print("=" * 60)