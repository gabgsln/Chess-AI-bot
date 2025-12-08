import chess
import numpy as np

from chesslib.preprocesing import clean_move_tokens

def eval_board_cp(board, engine, depth=10):
    """
    Version identique à ton notebook :
    - analyse Stockfish
    - retourne score.cp
    """
    info = engine.analyse(board, chess.engine.Limit(depth=depth))
    score = info["score"].pov(board.turn)

    return score.cp if score.cp is not None else 0


def extract_stockfish_features_from_moves(
    moves_str, 
    engine, 
    max_plies=30,   
    depth=10
):
    """
    Retourne un dict de features Stockfish à partir d'une string de coups.
    """
    board = chess.Board()
    tokens = clean_move_tokens(moves_str)
    
    evals = []         
    cp_losses = []      
    
    for i, san in enumerate(tokens):
        if i >= max_plies:
            break
        try:
            move = board.parse_san(san)
        except ValueError:
            break
        
        board.push(move)
        
        cp = eval_board_cp(board, engine, depth=depth)
        evals.append(cp)
        
        # perte de centipawns par rapport à la position précédente
        if len(evals) > 1:
            cp_losses.append(evals[-2] - evals[-1])
    
    if len(evals) == 0:

        return {
            "sf_num_evals": 0,
            "sf_mean_eval": 0.0,
            "sf_std_eval": 0.0,
            "sf_max_eval": 0.0,
            "sf_min_eval": 0.0,
            "sf_final_eval": 0.0,
            "sf_mean_cp_loss": 0.0,
            "sf_num_blunders": 0,
            "sf_num_mistakes": 0,
        }
    
    evals_arr = np.array(evals, dtype=float)
    BLUNDER_THR  = 300  # >3 pions
    MISTAKE_THR  = 150  
    abs_losses = np.abs(cp_losses)
    num_blunders = int((abs_losses > BLUNDER_THR).sum())
    num_mistakes = int(((abs_losses > MISTAKE_THR) & (abs_losses <= BLUNDER_THR)).sum())
    
    return {
        "sf_num_evals": len(evals_arr),
        "sf_mean_eval": float(evals_arr.mean()),
        "sf_std_eval": float(evals_arr.std()),
        "sf_max_eval": float(evals_arr.max()),
        "sf_min_eval": float(evals_arr.min()),
        "sf_final_eval": float(evals_arr[-1]),
        "sf_mean_cp_loss": float(np.mean(abs_losses)) if len(abs_losses) > 0 else 0.0,
        "sf_num_blunders": num_blunders,
        "sf_num_mistakes": num_mistakes,
    }
def extract_stockfish_features_from_moves(moves_str, engine, max_plies=30, depth=10):

    if not isinstance(moves_str, str):
        return {
            "sf_num_evals": 0,
            "sf_mean_eval": 0.0,
            "sf_std_eval": 0.0,
            "sf_max_eval": 0.0,
            "sf_min_eval": 0.0,
            "sf_final_eval": 0.0,
            "sf_mean_cp_loss": 0.0,
            "sf_num_blunders": 0,
            "sf_num_mistakes": 0,
            "sf_eval_slope": 0.0,
            "sf_improve_ratio": 0.0,
        }

    board = chess.Board()
    tokens = clean_move_tokens(moves_str)

    evals = []
    cp_losses = []

    for i, san in enumerate(tokens):
        if i >= max_plies:
            break
        try:
            move = board.parse_san(san)
        except ValueError:
            break

        board.push(move)
        cp = eval_board_cp(board, engine, depth=depth)
        evals.append(cp)

        if len(evals) > 1:
            cp_losses.append(evals[-2] - evals[-1])

    if len(evals) == 0:
        return {
            "sf_num_evals": 0,
            "sf_mean_eval": 0.0,
            "sf_std_eval": 0.0,
            "sf_max_eval": 0.0,
            "sf_min_eval": 0.0,
            "sf_final_eval": 0.0,
            "sf_mean_cp_loss": 0.0,
            "sf_num_blunders": 0,
            "sf_num_mistakes": 0,
            "sf_eval_slope": 0.0,
            "sf_improve_ratio": 0.0,
        }

    evals_arr = np.array(evals, dtype=float)

    BLUNDER_THR = 300
    MISTAKE_THR = 150

    abs_losses = np.abs(cp_losses)
    num_blunders = int((abs_losses > BLUNDER_THR).sum())
    num_mistakes = int(((abs_losses > MISTAKE_THR) & (abs_losses <= BLUNDER_THR)).sum())

    return {
        "sf_num_evals": len(evals_arr),
        "sf_mean_eval": float(evals_arr.mean()),
        "sf_std_eval": float(evals_arr.std()),
        "sf_max_eval": float(evals_arr.max()),
        "sf_min_eval": float(evals_arr.min()),
        "sf_final_eval": float(evals_arr[-1]),
        "sf_mean_cp_loss": float(abs_losses.mean()) if len(abs_losses) > 0 else 0.0,
        "sf_num_blunders": num_blunders,
        "sf_num_mistakes": num_mistakes,
        "sf_eval_slope": eval_slope(evals_arr),             
        "sf_improve_ratio": improvement_vs_loss(evals_arr),
    }

    