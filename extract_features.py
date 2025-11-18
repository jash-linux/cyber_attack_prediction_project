#!/usr/bin/env python3
"""Extract features from raw synthetic logs and create labels for next-hour attack prediction."""
import argparse, pandas as pd, os

def make_features(input_csv, out_csv, attack_threshold=10):
    df = pd.read_csv(input_csv, parse_dates=['timestamp'])
    df = df.sort_values('timestamp').reset_index(drop=True)
    # features are current-hour counts. Label is whether next hour has failed_logins > threshold
    df['next_failed'] = df['failed_logins'].shift(-1)
    df['attack'] = (df['next_failed'] > attack_threshold).astype(int)
    features = df.dropna().copy()
    features = features[['timestamp','failed_logins','successful_logins','unique_src_ips','port_scan_count','attack']]
    os.makedirs(os.path.dirname(out_csv) or '.', exist_ok=True)
    features.to_csv(out_csv, index=False)
    print('Wrote features to', out_csv, 'rows=', len(features))

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('--input', required=True)
    p.add_argument('--out', default='data/features.csv')
    p.add_argument('--threshold', type=int, default=10)
    args = p.parse_args()
    make_features(args.input, args.out, attack_threshold=args.threshold)
