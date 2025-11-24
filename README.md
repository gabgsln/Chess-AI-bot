# ♟️ Chess AI Bot — Machine Learning Project

**Goal:** Build an intelligent system that analyzes chess games to:
- Predict player **ELO**
- Forecast **game outcomes**
- Approximate a **dynamic evaluation bar**
- Characterize **player style** (positional vs tactical)
- Quantify **game complexity** and “human difficulty”

This project uses real game data from the **Lichess** database and combines:
- Classical machine learning (Random Forests, feature engineering)
- Chess engine analysis (**Stockfish** via `python-chess`)
- Custom metrics such as centipawn loss, blunders, and position volatility

---

## 📂 Project Overview

### Current Capabilities

✅ **Data pipeline**
- Load and clean Lichess games from a CSV file (`games.csv`)
- Remove duplicates
- Convert key columns to numeric types
- Create derived features:
  - `elo_diff`, `avg_rating`
  - Time control features from `increment_code`
  - Game duration flags (`short_game`, `long_game`, `game_duration_level`)
  - Opening cleaning: `opening_name_clean`, `is_popular_opening`

✅ **Exploratory Data Analysis (EDA)**
- Correlation matrix between ratings, turns, and derived features
- Rating distribution for White and Black
- Distribution of ELO difference (`elo_diff`)
- Top 10 most played openings

✅ **Winner Prediction (Classification)**
- **Target:** Winner of the game (White = 1, Black = 0)
- **Features:**
  - Numeric: `white_rating`, `black_rating`, `elo_diff`
  - Text: first *N* moves (e.g. first 25 plies) vectorized with `CountVectorizer`
- **Model:** `RandomForestClassifier`
- **Evaluation:**
  - Accuracy, Precision, Recall, F1-score, ROC-AUC
  - Confusion matrix & classification report
  - Train vs Test accuracy for overfitting check

✅ **ELO Prediction (Regression)**
Several models have been tested:

1. **Baseline ELO regressor**
   - Target: `white_rating`
   - Features: categorical and textual game metadata (openings, time control, etc.) encoded with `get_dummies`
   - Model: `RandomForestRegressor`
   - Metrics: RMSE, R²

2. **Stockfish-based feature model**
   - Uses `python-chess` + a local Stockfish engine
   - For each game, extracts features from the sequence of moves:
     - Number of evaluated positions: `sf_num_evals`
     - Mean, standard deviation, min, max, and final evaluation (centipawns)
     - Average centipawn loss: `sf_mean_cp_loss`
     - Number of blunders, mistakes, and imprecisions
   - These features alone already provide a strong signal for player strength

3. **Combined model (metadata + Stockfish)**
   - Merges classical metadata with engine-based features
   - Achieves significantly better **R²**, showing that:
     - Feature engineering is relevant
     - Stockfish-based metrics capture player strength well (especially centipawn loss & eval stability)

---

## 📊 Dataset

The dataset is a CSV extracted from Lichess with one row per game.

**Key columns:**

| Column              | Description                                           |
|---------------------|-------------------------------------------------------|
| `id`                | Unique game identifier                                |
| `rated`             | Whether the game is rated (True/False)               |
| `winner`            | `white`, `black`, or `draw`                          |
| `white_rating`      | White player's ELO                                    |
| `black_rating`      | Black player's ELO                                    |
| `moves`             | Sequence of moves in text format                      |
| `opening_name`      | Name of the opening                                   |
| `opening_eco`       | ECO code                                             |
| `turns`             | Number of half-moves (plies)                          |
| `victory_status`    | `mate`, `resign`, `outoftime`, etc.                  |
| `increment_code`    | Time control code (e.g., `300+3`)                     |

**Derived features include:**
- `elo_diff`, `avg_rating`
- `total_initial_time`
- Duration flags (`short_game`, `medium`, `long`, `very_long`)
- `opening_name_clean`, `is_popular_opening`
- Engine-based features: `sf_mean_eval`, `sf_std_eval`, `sf_mean_cp_loss`, `sf_num_blunders`, etc.

> ⚠️ Note: For engine-based features, make sure the `moves` column format (SAN vs UCI) matches the parsing function used (`parse_san` or `push_uci`).

---

## 🧠 Main Objectives (Roadmap)

### 1. ELO Prediction
- **Type:** Regression
- **Goal:** Estimate a player's ELO based on:
  - Opening choice
  - Game length
  - Time control
  - Engine-based features (centipawn loss, blunders, eval stability)
- **Current status:** Random Forest Regressor with promising R².

---

### 2. Winner Prediction
- **Type:** Classification
- **Goal:** Predict if White or Black wins using the first N moves + ratings.
- **Current status:** Working Random Forest Classifier with evaluation metrics.

---

### 3. Dynamic Evaluation Bar (Human-Based)
- **Type:** Sequence regression / time series
- **Goal:** Approximate an evaluation bar (like Stockfish) using:
  - Stockfish evals as “ground truth”
  - A learned model to approximate evaluation from features
- **Future work:**
  - Model eval as a function of move index (regression per ply)
  - Visualize evaluation over time for a given game

---

### 4. Player Style Classification
- **Type:** Clustering or classification
- **Goal:** Characterize players as:
  - **Positional** (Capablanca-like)
  - **Tactical** (Morphy-like)
- **Features (planned):**
  - Average centipawn loss
  - Number of tactical swings (high eval volatility)
  - Frequency of sharp openings (Sicilian, King’s Gambit, etc.)
  - Game complexity metrics

---

### 5. Game Complexity & Human Difficulty Coefficient
- **Goal:** Quantify how “difficult” a game is for a human:
  - Entropy of positions
  - Branching factor estimates
  - Eval volatility
- **Use case:** Adjust AI difficulty to simulate realistic human opponents for different rating brackets.

---

## 🛠️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/chess-ai-bot.git
cd chess-ai-bot
