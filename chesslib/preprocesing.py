import pandas as pd

RESULT_TOKENS = {"1-0", "0-1", "1/2-1/2", "*"}


def clean_move_tokens(moves_str: str):
    tokens = moves_str.strip().split()
    clean = []
    for tok in tokens:
        if tok.endswith("."):
            continue
        if tok in RESULT_TOKENS:
            continue
        clean.append(tok)
    return clean


def clean_opening_name(name: str):
    if not isinstance(name, str):
        return "unknown"
    return name.lower().replace(":", "").strip()


def preprocess_games(df: pd.DataFrame):
    df = df.copy()
    df["opening_name_clean"] = df["opening_name"].apply(clean_opening_name)
    df["elo_diff"] = df["white_rating"] - df["black_rating"]
    df["avg_rating"] = (df["white_rating"] + df["black_rating"]) / 2

    return df
