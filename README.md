# Chess Game Analysis

**Goal:** Build an intelligent system that analyzes chess games to:
- Predict player **ELO**
- Forecast **game outcomes**

This project uses real game data from the **Lichess** database and combines:
- Classical machine learning (Random Forests, feature engineering)
- Chess engine analysis (**Stockfish** via `python-chess`)
- Custom metrics such as centipawn loss, blunders, and position volatility

## Evaluation scope

The notebooks explore rating estimation and game-outcome classification using Lichess game records and Stockfish features. Full-game duration and end-of-game engine statistics are available for retrospective analysis. For an early-game prediction, restrict features to the selected move cutoff and fit preprocessing only on the training split. For rating estimation, exclude any input derived from the target rating, including rating differences or averages that contain it.

## Project overview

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
**✅ Winner Prediction (Classification)**
  -Target: Winner of the game (White = 1, Black = 0)
  -Features:Numeric: white_rating, black_rating, elo_diff
  -Text: first N moves (e.g. first 25 plies) vectorized with CountVectorizer
  -Mathematical features: evaluation mean, volatility (std), improvement ratio, entropy of the evaluation curve
  -Engine-based signals: mistake/blunder counts, evaluation drift (slope), positional complexity, etc.
  -Model: RandomForestClassifier
 - Evaluation:
 -Accuracy, Precision, Recall, F1-score, ROC-AUCConfusion matrix & classification report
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
   - Explores whether combining both feature sets improves held-out R²:
     - Feature engineering is relevant
     - Stockfish-based metrics capture player strength well (especially centipawn loss & eval stability)
4.   **Full-game PCA + Stockfish feature fusion**
    -Applies PCA on the full sequence of move embeddings to compress each game into a small number of latent positional/style components.
    -Combines these PCA components with Stockfish evaluation statistics (volatility, drift, error profile, entropy), creating a richer and more global representation of playing strength.
    -Explores whether full-game style features and engine evaluations add complementary information.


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

```bash
git clone https://github.com/gabgsln/Chess-AI-bot.git
cd Chess-AI-bot

```
