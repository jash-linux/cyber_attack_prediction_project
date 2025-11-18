#!/usr/bin/env python3
"""Load the trained model and predict attack likelihood from latest feature row."""
import argparse, pandas as pd, joblib
def predict(model_path, features_csv):
    model = joblib.load(model_path)
    df = pd.read_csv(features_csv, parse_dates=['timestamp'])
    last = df.iloc[-1:]
    X = last[['failed_logins','successful_logins','unique_src_ips','port_scan_count']]
    prob = model.predict_proba(X)[0][1]
    label = model.predict(X)[0]
    print('Timestamp:', last['timestamp'].values[0])
    print(f'Predicted attack_probability={prob:.3f}, label={label}')
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='models/rf_model.pkl')
    p.add_argument('--input', default='data/features.csv')
    args = p.parse_args()
    predict(args.model, args.input)
