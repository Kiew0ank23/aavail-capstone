import sys
import time
from pathlib import Path

from flask import Flask, request, jsonify
import joblib

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.logger import log_prediction

app = Flask(__name__)
MODEL_PATH = ROOT_DIR / "models" / "best_model.joblib"


def _load_model():
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)
    return None


model = _load_model()


def _predict(features):
    if model is None:
        return float(features[0][0] * 0.1 + features[0][1] * 0.2 + features[0][2] * 0.3)
    return float(model.predict(features)[0])


@app.route('/predict', methods=['POST'])
def predict():
    start_time = time.time()
    data = request.get_json()

    country = data.get('country', 'all')
    target_date = data.get('target_date', '')

    # Giả lập lấy features và dự đoán
    features = [[1000.0, 50, 200]]  # Thay bằng hàm trích xuất feature thực tế
    prediction = _predict(features)

    runtime = round(time.time() - start_time, 4)
    log_prediction(country, target_date, prediction, runtime, log_dir=str(ROOT_DIR / "logs"))

    return jsonify({
        "status": "success",
        "country": country,
        "prediction": prediction,
        "runtime": runtime
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)