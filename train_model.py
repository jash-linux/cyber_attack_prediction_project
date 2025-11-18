#!/usr/bin/env python3
"""Train a RandomForest classifier to predict next-hour attack likelihood."""
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score
from joblib import dump
import os, argparse

def train(input_csv, out_model):
    df = pd.read_csv(input_csv, parse_dates=['timestamp'])
    X = df[['failed_logins','successful_logins','unique_src_ips','port_scan_count']]
    y = df['attack']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    proba = model.predict_proba(X_test)[:,1]
    print('Classification report:')
    print(classification_report(y_test, preds))
    try:
        print('ROC AUC:', roc_auc_score(y_test, proba))
    except Exception:
        pass
    os.makedirs(os.path.dirname(out_model) or '.', exist_ok=True)
    dump(model, out_model)
    print('Saved model to', out_model)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', '-i', required=True)
    parser.add_argument('--model', '-m', default='models/rf_model.pkl')
    args = parser.parse_args()
    train(args.input, args.model)
