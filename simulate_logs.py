#!/usr/bin/env python3
"""Generate synthetic log-like CSV with hourly granularity events (for training/demo)."""
import argparse, csv, random, time
from datetime import datetime, timedelta

def generate_rows(days=7, start=None):
    if start is None:
        start = datetime.utcnow() - timedelta(days=days)
    rows = []
    current = start.replace(minute=0, second=0, microsecond=0)
    end = start + timedelta(days=days)
    while current < end:
        # base normal traffic
        base_failed = random.randint(0,2)
        base_success = random.randint(10,50)
        unique_ips = random.randint(1,5)
        port_scans = 0
        # Occasionally simulate attack surge
        if random.random() < 0.03:  # 3% chance of an attack hour
            base_failed += random.randint(20,100)
            base_success += random.randint(0,20)
            unique_ips += random.randint(5,50)
            port_scans = random.randint(1,10)
        rows.append({
            'timestamp': current.isoformat(),
            'failed_logins': base_failed,
            'successful_logins': base_success,
            'unique_src_ips': unique_ips,
            'port_scan_count': port_scans
        })
        current += timedelta(hours=1)
    return rows

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--days', type=int, default=7)
    p.add_argument('--out', default='data/synthetic_logs.csv')
    args = p.parse_args()

    rows = generate_rows(days=args.days)
    # ensure output dir
    import os
    os.makedirs('data', exist_ok=True)
    with open(args.out, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['timestamp','failed_logins','successful_logins','unique_src_ips','port_scan_count'])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    print('Wrote', args.out, 'rows=', len(rows))

if __name__ == "__main__":
    main()
