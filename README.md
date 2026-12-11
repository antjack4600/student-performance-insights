# Student Performance & Learning Insights (Stardom, 2026-2027)

A data analysis project built on real Stardom school assessment data for the 2026-2027 school year. The scripts pull structure out of complex spreadsheets, then produce analysis and figures.

> **Data note:** This repository includes real student names and scores, per project owner confirmation (school permission was stated). Handle and share the data responsibly.

## Purpose
- Map assessment performance by class, grade, and subject.
- Show real data workflows end to end: extracting from tricky spreadsheets, cleaning and validating, analyzing, visualizing, and reporting.
- Provide a reproducible workflow (notebook plus scripts) that others can extend with more class records and grading or progress materials.

## Data source (read-only origin)
- Primary file: `2026-2027 Test Scores for Diagnostic Tests and Unit Tests .xlsx` (read from Google Drive during the build; a read-only copy is at `data/raw/2026-2027_Test_Scores.xlsx`).
- Additional context file: `data/raw/Peter_Grade5_Class_Record_26-27.xlsx`.
- Sheets and classes: KG (Panda), KG (Penguins), Grade 1 (Koala, Kangaroo), Grade 2 (Flamingo, Fox, Falcon), Grade 3 (Ladybug, Lion, Leopard), Grade 4 (Microsoft, Apple), Grade 5 (Amazon), Grade 6 (Tesla), Grade 7 (Oracle).

## Project structure
```text
student-performance-insights/
├─ data/
│  ├─ raw/                      # source spreadsheets (read-only copies)
│  └─ processed/                # extracted/cleaned datasets
│     ├─ test_scores_long.csv
│     ├─ students.csv
│     ├─ column_labels.json
│     └─ ...
├─ notebooks/
│  └─ analysis.ipynb
├─ src/
│  ├─ extract_test_scores.py    # parse workbook sheets into records
│  └─ analyze.py                # analysis, stats, figures
├─ reports/
│  ├─ figures/
│  └─ summary.md
├─ external/                    # requested reference repos/tools (where available)
├─ pyproject.toml
└─ README.md
```

## Setup
Python 3.12+ and [uv](https://github.com/astral-sh/uv):

```bash
uv sync
```

Core dependencies: `pandas`, `openpyxl`, `matplotlib`, `seaborn`, `jupyter`, `tabulate`.

## How to run
```bash
# 1) Extract structured data from the test scores workbook
uv run python src/extract_test_scores.py \
  --input data/raw/2026-2027_Test_Scores.xlsx \
  --out-long data/processed/test_scores_long.csv \
  --out-students data/processed/students.csv \
  --out-labels data/processed/column_labels.json

# 2) Run the analysis and generate figures/summary
uv run python src/analyze.py \
  --long data/processed/test_scores_long.csv \
  --students data/processed/students.csv \
  --figdir reports/figures \
  --summary reports/summary.md

# 3) Explore the notebook
uv run jupyter lab notebooks/analysis.ipynb
```

## Outputs
- Processed data in `data/processed/`: assessment-level records, students by sheet, column labels.
- Figures in `reports/figures/`.
- A summary at `reports/summary.md` (class and subject stats, Microsoft view of Grade 4).

## Method notes
- The source workbook uses wide, multi-row headers and mixed assessment fields. Extraction parses sheet headers and labels and emits assessment-level records.
- Percentages derive where possible from given marks over max marks, or from explicit percentage or ratio fields. Blank and missing entries are excluded from percent calculations.
- Findings describe patterns in the recorded assessments. They are not causal conclusions. Coverage varies by class, subject, and assessment.

## Tools and referenced repos
- Core stack: [pandas](https://github.com/pandas-dev/pandas), [openpyxl](https://github.com/openpyxl/openpyxl), [matplotlib](https://github.com/matplotlib/matplotlib), [seaborn](https://github.com/mwaskom/seaborn), [Jupyter](https://github.com/jupyterlab/jupyterlab).
- Other tools requested or available: [ydata-profiling](https://github.com/ydata-profiling/ydata-profiling), [pandas-ai](https://github.com/sinaptik-ai/pandas-ai) (topic: [ai-analytics](https://github.com/topics/ai-analytics)). Some optional tools may need compatible dependency versions or API keys and are not required for the core reproducible analysis.

## Next steps
- Extend extraction to more class record files and grading or progress folders.
- Add attendance and study-habit fields where available.
- Add longitudinal tracking across terms and richer data-quality reporting.
