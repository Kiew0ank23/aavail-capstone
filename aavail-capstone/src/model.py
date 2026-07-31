import os
import joblib
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

def model_train(df, saved_model_dir="models/"):
    # Tạo feature đơn giản từ lag/chuỗi thời gian
    df['target'] = df['revenue'].shift(-30) # Dự đoán 30 ngày tới
    df_clean = df.dropna()
    
    X = df_clean[['revenue', 'invoices', 'views']]
    y = df_clean['target']
    
    # 1. Baseline Model
    baseline = Ridge()
    baseline.fit(X, y)
    
    # 2. Candidate Model
    candidate = RandomForestRegressor(n_estimators=100, random_state=42)
    candidate.fit(X, y)
    
    # Chọn model tốt hơn (ví dụ candidate)
    os.makedirs(saved_model_dir, exist_ok=True)
    joblib.dump(candidate, os.path.join(saved_model_dir, "best_model.joblib"))
    print("Model trained and saved successfully.")