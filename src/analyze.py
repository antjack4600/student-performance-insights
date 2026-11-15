import argparse
import re
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import math
import seaborn as sns

sns.set_theme(style='whitegrid')


def to_numeric_safe(s):
    try:
        if s is None:
            return None
        x = str(s).strip().replace('%','')
        if x == '' or x.lower() in {'na','n/a','absent','ab'}:
            return None
        # ratios like 0.8 are fine; numbers
        return float(x)
    except Exception:
        return None


def classify_label(label):
    if label is None or (isinstance(label, float) and pd.isna(label)):
        label = ''
    label = str(label)
    l = label.lower()
    subject = 'Other'
    for key, name in [('ela', 'ELA'), ('math', 'Math'), ('science', 'Science'), ('social', 'Social Studies')]:
        if key in l:
            subject = name
            break
    m = re.search(r'given marks[^\d]*\(?\s*(\d+(?:\.\d+)?)\s*\)?', l)
    max_marks = float(m.group(1)) if m else None
    kind = 'score'
    if 'percentage' in l or 'marks by' in l:
        kind = 'percentage'
    elif 'quizz' in l or 'quiz' in l:
        kind = 'quiz'
    elif 'project' in l or 'presentation' in l:
        kind = 'project'
    assessment = label.split('|')[0].strip() if label else ''
    return subject, assessment, kind, max_marks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--long', required=True)
    ap.add_argument('--students', required=True)
    ap.add_argument('--figdir', required=True)
    ap.add_argument('--summary', required=True)
    args = ap.parse_args()

    df = pd.read_csv(args.long)
    students = pd.read_csv(args.students)
    figdir = Path(args.figdir)
    figdir.mkdir(parents=True, exist_ok=True)

    meta = df['assessment_label'].apply(classify_label)
    df['subject'] = meta.apply(lambda x: x[0])
    df['assessment'] = meta.apply(lambda x: x[1])
    df['measure_kind'] = meta.apply(lambda x: x[2])
    df['max_marks'] = meta.apply(lambda x: x[3])
    df['value_num'] = df['value'].apply(to_numeric_safe)

    # derive percent where possible
    def pct(row):
        v = row['value_num']
        if v is None:
            return None
        if row['measure_kind'] == 'percentage':
            # some are 0-1 ratios, some 0-100
            return v*100 if v <= 1.0 else v
        if row['max_marks'] and row['max_marks'] > 0:
            return (v / row['max_marks']) * 100
        # if value looks like 0-1
        if 0 <= v <= 1.0:
            return v*100
        return None
    df['percent'] = df.apply(pct, axis=1)

    # student-level average percent per sheet & overall
    valid = df.dropna(subset=['percent']).copy()
    student_perf = valid.groupby(['sheet','student_name'], as_index=False)['percent'].mean().rename(columns={'percent':'avg_percent'})
    student_perf['avg_percent'] = student_perf['avg_percent'].round(2)

    sheet_stats = student_perf.groupby('sheet')['avg_percent'].agg(['count','mean','median','min','max','std']).reset_index().round(2)
    subject_stats = valid.groupby('subject')['percent'].agg(['count','mean','median','min','max','std']).reset_index().round(2)

    # Figures
    plt.figure(figsize=(10,6))
    order = sheet_stats.sort_values('mean', ascending=False)['sheet']
    sns.boxplot(data=student_perf, x='sheet', y='avg_percent', order=order)
    plt.xticks(rotation=45, ha='right')
    plt.title('Average Student Performance (%) by Class Sheet')
    plt.ylabel('Average percent (across recorded assessments)')
    plt.xlabel('Class sheet')
    plt.tight_layout()
    plt.savefig(figdir/'avg_percent_by_sheet_boxplot.png', dpi=150)
    plt.close()

    plt.figure(figsize=(8,5))
    sns.histplot(student_perf['avg_percent'], bins=20, kde=True)
    plt.title('Distribution of Student Average Performance (%)')
    plt.xlabel('Average percent')
    plt.tight_layout()
    plt.savefig(figdir/'student_avg_distribution.png', dpi=150)
    plt.close()

    plt.figure(figsize=(8,5))
    subj_order = subject_stats.sort_values('mean', ascending=False)['subject']
    sns.barplot(data=subject_stats, x='subject', y='mean', order=subj_order)
    plt.title('Mean Recorded Score (%) by Subject (where derivable)')
    plt.ylabel('Mean percent')
    plt.tight_layout()
    plt.savefig(figdir/'mean_percent_by_subject.png', dpi=150)
    plt.close()

    # top/bottom overall
    top = student_perf.sort_values('avg_percent', ascending=False).head(15)
    bottom = student_perf.sort_values('avg_percent', ascending=True).head(15)

    # Microsoft class focus
    ms = student_perf[student_perf['sheet'].str.contains('Microsoft', case=False, na=False)].sort_values('avg_percent', ascending=False)

    student_perf.to_csv(Path(args.summary).parent / 'student_avg_percent.csv', index=False)
    sheet_stats.to_csv(Path(args.summary).parent / 'sheet_stats.csv', index=False)
    subject_stats.to_csv(Path(args.summary).parent / 'subject_stats.csv', index=False)
    ms.to_csv(Path(args.summary).parent / 'microsoft_class_performance.csv', index=False)

    lines = []
    lines.append('# Analysis Summary (2026-2027 Test Scores)')
    lines.append('')
    lines.append(f"- Source sheets: {df['sheet'].nunique()}")
    lines.append(f"- Student records (sheet/name rows): {len(students)}")
    lines.append(f"- Extracted assessment entries: {len(df)}")
    lines.append(f"- Entries with derivable percent: {len(valid)}")
    lines.append(f"- Overall mean of student average percent: {student_perf['avg_percent'].mean():.2f}%")
    lines.append('')
    lines.append('## Sheet/class performance (student average %)')
    lines.append(sheet_stats.to_markdown(index=False))
    lines.append('')
    lines.append('## Subject performance (recorded entries %)')
    lines.append(subject_stats.to_markdown(index=False))
    lines.append('')
    lines.append('## Grade 4 (Microsoft) class (avg % across recorded assessments)')
    if len(ms):
        lines.append(ms.to_markdown(index=False))
    else:
        lines.append('No Microsoft sheet data found.')
    lines.append('')
    lines.append('## Notes')
    lines.append('- Percentages are derived from recorded given marks/max marks or percentage/ratio fields where available; blank/missing entries are excluded from percent calculations.')
    lines.append('- Results show associations/patterns in recorded assessments, not causal conclusions.')
    Path(args.summary).write_text('\n'.join(lines), encoding='utf-8')
    print('wrote summary and figures')

if __name__ == '__main__':
    main()
