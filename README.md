# V1 model — Group 7

Survey linear regression that predicts a venue `overall_rating` from match and constraint features. Recommend if the predicted rating is **≥ 7**. This repo is training and evaluation only. The Flask app lives in [class_project](https://github.com/bigballyguy214/class_project).

Same script as [Litwee/Model](https://github.com/Litwee/Model).

## Features

- `genre_match`, `vibe_match`, `size_match`
- `over_budget`, `crowd_age_gap`, `different_borough`, `wait_over_limit_min`

Target: `overall_rating`. Data: `data/survey_regression_data.csv`.

## Setup

```bash
git clone https://github.com/bigballyguy214/V1_model.git
cd V1_model
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt notebook
```

On Windows: `.\.venv\Scripts\activate`.

## Run

The script uses Jupyter’s `display()`, so run it as a notebook:

```bash
jupyter notebook model.py
```

Then run all cells. You should see coefficients, a dummy-mean baseline vs OLS (R² / MSE), and one test-row recommendation.

To run as a script, install IPython (`pip install ipython`) then:

```bash
python model.py
```

Fitting stays here. Copy the printed intercept and weights into the app repo; do not import this script from the Flask app.
