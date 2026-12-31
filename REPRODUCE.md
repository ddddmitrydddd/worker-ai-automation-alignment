# Reproduce locally

Python 3.12 is recommended. Extract this repository, open Terminal, type `cd ` (including the space), drag the extracted folder into Terminal, and press Return.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/acquire.py
python src/extract.py
python src/run.py
```

If the downloads fail or hashes differ, obtain the five original files from your retained private checkpoint or the source repositories and place them in `data/raw/` using the exact names in `data/sources.json`. The script tries documented candidate revision URLs first, then main URLs; hashes are mandatory. The candidate versions were identified from source repository history but these remote bytes could not be re-downloaded in the final environment. Local archived originals passed all five hash checks. No data are included in the compendium.

The pipeline produces local row-level intermediate CSVs under `data/work/`, aggregate text and focal model CSV in `results/`, and plots in `figures/`. Compare focal estimates with the archived outputs (minor last-digit variation is possible across package/platform versions). Do not upload `data/raw/` or `data/work/`. The historical custom extractor is retained for audit only and requires Thrift and Linux libsnappy; it is **not** needed to reproduce the main analysis. To check the historical CSVs against PyArrow, copy `17_matches.csv.gz` and `17_tasks.csv.gz` from the research/ folder in checkpoint_02_full_audit.zip into `data/work/` and run `python src/verify_extraction.py` **before** standard extraction. To inspect the text-screen sample locally: `python src/23_matching_audit.py --show`; do not post the output.

The final audit used a freshly created project directory and a new virtual environment inheriting a preinstalled package stack (see `requirements-tested.txt`), not an independent package installation or a separate human auditor. All archived originals were read with PyArrow; both extraction paths were compared. See `results/TEST_STATUS.md`.

For a full two-path replay using retained legacy CSVs, run `python src/replay_audit.py /path/to/legacy_csv_directory`. It makes temporary fresh directories, validates inputs, replays the analyses and tests integrated rows and aggregate outputs. To regenerate the manuscript PDF (optional), install ReportLab and DejaVu fonts, set `PROJECT4_FONT_DIR` to their directory if needed, then run `python src/render_documents.py`.
