import os
import csv
from datetime import datetime

def log_prediction(country, target_date, prediction, runtime, log_dir="logs/"):
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, "predictions.csv")
    file_exists = os.path.isfile(log_file)
    
    with open(log_file, mode='a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "country", "target_date", "prediction", "runtime"])
        writer.writerow([datetime.now().isoformat(), country, target_date, prediction, runtime])