import os
import json
import pandas as pd

def fetch_data(data_dir):
    all_files = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if f.endswith('.json')]
    df_list = []
    for file in all_files:
        with open(file, 'r') as f:
            data = json.load(f)
            df_list.append(pd.DataFrame(data))
    
    df = pd.concat(df_list, ignore_index=True)
    # Xử lý ngày tháng & sort
    df['date'] = pd.to_datetime(df[['year', 'month', 'day']])
    df['customer_id'] = df['customer_id'].fillna('UNKNOWN')
    return df

def convert_to_ts(df, country='all'):
    if country != 'all':
        df = df[df['country'] == country]
    
    # Gom nhóm theo ngày
    daily_df = df.groupby('date').agg({
        'price': 'sum',
        'invoices': 'count',
        'views': 'sum'
    }).reset_index()
    daily_df.rename(columns={'price': 'revenue'}, inplace=True)
    return daily_df