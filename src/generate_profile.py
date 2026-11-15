"""Optional: generate a ydata-profiling report if the package is available.

Usage:
  uv run python src/generate_profile.py --input data/processed/student_avg_percent.csv --out reports/profile_student_avg.html
"""
import argparse
from pathlib import Path

import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    ap.add_argument('--out', required=True)
    args = ap.parse_args()
    try:
        from ydata_profiling import ProfileReport
    except Exception as e:
        print('ydata-profiling not available in this environment:', e)
        print('See external/ydata-profiling or install a compatible version to use this script.')
        return
    df = pd.read_csv(args.input)
    profile = ProfileReport(df, title='Student Performance Profile', explorative=True)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    profile.to_file(args.out)
    print('wrote', args.out)


if __name__ == '__main__':
    main()
