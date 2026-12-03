# Nova audience-share forecast

Take-home assignment for the ML Tech Lead role at TV Nova. The task: forecast the audience share (15–54) for every timeslot one week ahead across the four main channels, and turn the result into a decision that Sales, Programming and the CFO can act on.

## Result in one line

A simple proof-of-concept model forecasts Nova's share one week ahead about **24% closer to the actual share** than the 3-month average (3.8 vs 5.0 share points average gap). It is better in **every month of 2023**, on months it never saw during training. At an assumed 3:1 cost ratio (underselling vs make-goods), selling on the model cuts total forecast-error cost by about 38%.

## What is where

| Folder | What it holds |
| --- | --- |
| `deliverables/` | The finished documents: system design and roadmap / strategy memo. The executive presentation is shared alongside them. |
| `notebooks/` | The analysis, in order: `01_eda.ipynb` (what drives share, how the 3-month baseline works), `02_model.ipynb` (model and honest week-ahead backtest), `03_business.ipynb` (selling level, cost dial, what Programming can use). |
| `src/` | Code the notebooks share: `data.py` (load and clean), `features.py` (inputs known 7 days ahead), `model.py` (gradient-boosted trees and the walk-forward backtest). |
| `notes/` | Working notes behind the presentation: questions for stakeholders, key messages, deck draft. |

## How the model is tested

- Every input is restricted to what is known 7 days before the slot airs, including the 3-month baseline itself.
- Walk-forward backtest: each month from January 2023 to mid-January 2024 is forecast by a model trained only on data from at least 7 days earlier, then retrained for the next month.
- The benchmark is the 3-month average exactly as given in the data.

## Run it

Requires Python 3.11 or later.

```bash
pip install -r requirements.txt
mkdir -p data/raw data/processed
curl -o data/raw/data.csv https://pub-db5679e69cc4407a89dc460661812ec6.r2.dev/data.csv
jupyter lab notebooks/
```

Run the notebooks in order (01 → 02 → 03). The dataset is not stored in this repository; it is downloaded from the link in the assignment brief.
