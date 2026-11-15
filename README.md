# Student Performance & Learning Insights (Stardom, 2026-2027)

Portfolio-ready data analysis project exploring student performance using real Stardom school assessment data (2026-2027), with a focus on diagnostic/unit test scores across classes and subjects.

> **Data note:** This repository includes real names and scores per project owner confirmation (school permission stated). Handle and share responsibly.

## Purpose
- Analyze assessment performance patterns to support learning insights (by class/grade and subject).
- Demonstrate practical data skills: extraction from complex spreadsheets, cleaning/validation, analysis, visualization, and reporting.
- Provide a reproducible workflow (notebook + scripts) that can be extended to additional class records and grading/progress materials.

## Data source (read-only origin)
- Primary source file: `2026-2027 Test Scores for Diagnostic Tests and Unit Tests .xlsx` (Google Drive, read-only access during project build).
- Local copy included: `data/raw/2026-2027_Test_Scores.xlsx`
- Sheets/classes: KG (Panda), KG (Penguins), Grade 1 (Koala), G1 (Kangaroo), Grade 2 (Flamingo/Fox/Falcon), Grade 3 (Ladybug/Lion/Leopard), Grade 4 (Microsoft/Apple), Grade 5 (Amazon), Grade 6 (Tesla), Grade 7 (Oracle).
- Contents: student names and recorded assessment scores/percentages across subjects/tests (diagnostic, unit tests, quizzes/projects, etc.; availability varies by class/sheet).
- Additional raw file included for context: `data/raw/Peter_Grade5_Class_Record_26-27.xlsx`.

## Project structure
```text
student-performance-insights/
├─ data/
│  ├─ raw/                         # source spreadsheets (read-only copies)
│  └─ processed/                   # extracted/cleaned datasets
│     ├─ test_scores_long.csv      # assessment-level records
│     ├─ students.csv              # student rows by sheet
│     ├─ column_labels.json         # parsed column header labels
│     ├─ student_avg_percent.csv   # per-student average % (derived)
│     ├─ sheet_stats.csv           # class/sheet summary stats
│     ├─ subject_stats.csv         # subject summary stats
│     └─ microsoft_class_performance.csv
├─ notebooks/
│  └─ analysis.ipynb               # exploratory analysis & reporting
├─ src/
│  ├─ extract_test_scores.py       # parse workbook sheets into structured data
│  └─ analyze.py                   # analysis, stats, and figures
├─ reports/
│  ├─ figures/                     # generated charts
│  └─ summary.md                   # generated findings summary
├─ external/                       # requested reference repos/tools (as available)
├─ pyproject.toml
└─ README.md
```

## Setup
This project uses Python (3.12+) and [uv](https://github.com/astral-sh/uv).

```bash
# from project root
uv sync
```

Core dependencies: `pandas`, `openpyxl`, `matplotlib`, `seaborn`, `jupyter`, `tabulate` (plus related tooling installed in the environment).

## How to run
```bash
# 1) Extract structured data from the 2026-2027 test scores workbook
uv run python src/extract_test_scores.py \
  --input data/raw/2026-2027_Test_Scores.xlsx \
  --out-long data/processed/test_scores_long.csv \
  --out-students data/processed/students.csv \
  --out-labels data/processed/column_labels.json

# 2) Run analysis and generate figures/summary
uv run python src/analyze.py \
  --long data/processed/test_scores_long.csv \
  --students data/processed/students.csv \
  --figdir reports/figures \
  --summary reports/summary.md

# 3) Open the notebook
uv run jupyter lab notebooks/analysis.ipynb
```

## Outputs
- **Processed data:** `data/processed/*.csv`, `data/processed/column_labels.json`
- **Figures:** `reports/figures/avg_percent_by_sheet_boxplot.png`, `reports/figures/student_avg_distribution.png`, `reports/figures/mean_percent_by_subject.png`
- **Summary:** `reports/summary.md` (class/subject stats, Grade 4 Microsoft view, notes)

## Method & notes
- The source workbook uses wide, multi-row headers and mixed assessment fields; extraction parses sheet headers/labels and emits assessment-level records.
- Percentages are derived where possible from given marks/max marks or explicit percentage/ratio fields; missing/blank entries are excluded from percent calculations.
- Findings reflect **associations/patterns in recorded assessments**, not causal conclusions. Coverage varies by class, subject, and assessment.

## Tools & repos referenced
- Core stack: [pandas](https://github.com/pandas-dev/pandas), [openpyxl](https://github.com/openpyxl/openpyxl), [matplotlib](https://github.com/matplotlib/matplotlib), [seaborn](https://github.com/mwaskom/seaborn), [Jupyter](https://github.com/jupyterlab/jupyterlab).
- AI-analytics/topic & requested repos: [github.com/topics/ai-analytics](https://github.com/topics/ai-analytics) (topic), [ydata-profiling/ydata-profiling](https://github.com/ydata-profiling/ydata-profiling), [sinaptik-ai/pandas-ai](https://github.com/sinaptik-ai/pandas-ai). Where available, these are included under `external/` and/or installed in the environment; some optional tools may require compatible dependency versions or API keys and are not required for the core reproducible analysis.

## Next steps
- Extend extraction to all 26-27 class record files and 2026-2027 grading/progress folders.
- Incorporate attendance/study-habit fields where available.
- Add longitudinal tracking across terms/assessments and richer data-quality reporting.
