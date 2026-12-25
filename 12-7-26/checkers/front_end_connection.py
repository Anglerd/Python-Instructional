import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
# pip install flask flask-cors

import db_connector
import check_logic

N = check_logic.ROW_SIZE
LAST = check_logic.CODE_ROW_MAX
MAX_IDX = check_logic.MAX_INDEX

app = Flask(__name__)
CORS(app)

chain_lock = {}
history = {}

def board_to_json(board):
    grid = []
    for r in range(N):
        row = []
        for c in range(N):
            p = board[r * N + c]
            if p.color == 0:
                row.append(None)
            else:
                row.append({"color": p.color, "king": bool(p.king)})
        grid.append(row)
    return grid

def copy_board(board):
    copied = []
    for p in board:
        clone = check_logic.piece(p.color)
        clone.king = p.king
        copied.append(clone)
    return copied

def save_snapshot(game_id, board, turn):
    history.setdefault(game_id, []).append({
        "board": copy_board(board),
        "turn": turn,
        "locked": chain_lock.get(game_id)
    })

def write_board(board, game_id):
    for idx, p in enumerate(board):
        r, c = divmod(idx, N)
        db_connector.update_cell(r, c, p.color, game_id, p.king)

def find_priority_captures(player, board):
    out = set()
    for idx, p in enumerate(board):
        if p.color != player:
            continue
        r0, c0 = divmod(idx, N)
        for dc in (-1, 1):
            for dr in (-1, 1):
                if not p.king and dr != player:
                    continue
                mr, mc = r0 + dr, c0 + dc
                if not (0 <= mr < N and 0 <= mc < N):
                    continue
                mid = board[mr * N + mc]
                if mid.color != -player:
                    continue
                lr, lc = r0 + 2 * dr, c0 + 2 * dc
                if not (0 <= lr < N and 0 <= lc < N):
                    continue
                if board[lr * N + lc].color == 0:
                    out.add(idx)
    return out

def legal_moves(player, board, locked=None):
    """Return every legal step or jump for player as from/to squares.

    Captures are mandatory. A locked piece is in the middle of a capture
    chain, so only that piece's jumps are legal.
    """
    moves = []
    capture_pieces = find_priority_captures(player, board)
    must_capture = bool(capture_pieces) or locked is not None
    if locked is not None:
        piece_indices = [locked]
    else:
        piece_indices = range(N * N)

    for idx in piece_indices:
        p = board[idx]
        if p.color != player:
            continue
        if must_capture and idx not in capture_pieces:
            continue
        r0, c0 = divmod(idx, N)
        for dc in (-1, 1):
            for dr in (-1, 1):
                if not p.king and dr != player:
                    continue
                if must_capture:
                    mr, mc = r0 + dr, c0 + dc
                    lr, lc = r0 + 2 * dr, c0 + 2 * dc
                    if not (0 <= mr < N and 0 <= mc < N and 0 <= lr < N and 0 <= lc < N):
                        continue
                    if board[mr * N + mc].color != -player:
                        continue
                    if board[lr * N + lc].color != 0:
                        continue
                    moves.append({
                        "from_row": r0, "from_col": c0,
                        "to_row": lr, "to_col": lc,
                    })
                else:
                    nr, nc = r0 + dr, c0 + dc
                    if 0 <= nr < N and 0 <= nc < N and board[nr * N + nc].color == 0:
                        moves.append({
                            "from_row": r0, "from_col": c0,
                            "to_row": nr, "to_col": nc,
                        })
    return moves

def has_legal_moves(player, board):
    return bool(legal_moves(player, board))

def state_payload(game_id, board, turn, winner=None):
    payload = {
        "game_id": game_id,
        "board": board_to_json(board),
        "turn": turn,
        "legal_moves": [] if winner else legal_moves(turn, board, chain_lock.get(game_id)),
    }
    locked = chain_lock.get(game_id)
    if locked is not None and winner is None:
        row, col = divmod(locked, N)
        payload["continue_from"] = {"row": row, "col": col}
    if winner is not None:
        payload["winner"] = winner
    return payload

def has_pieces(player, board):
    return any(p.color == player for p in board)

def promote_kings(board, game_id):
    for idx, p in enumerate(board):
        if p.color == 0 or p.king:
            continue
        r = idx // N
        if (p.color == 1 and r == LAST) or (p.color == -1 and r == 0):
            p.set_king()
            c = idx % N
            db_connector.update_cell(r, c, p.color, game_id, True)

def load_game_state(game_id):
    try:
        result = db_connector.get_game(game_id)
        if result is None:
            return None, None, None
        gid, turn, board = result
        if not board:
            return None, None, None
        return gid, turn, board
    except Exception as exc:
        print("load_game_state:", exc)
        return None, None, None

@app.route("/api/undo", methods=["POST"])
def undo_move():
    data = request.get_json(silent=True) or {}
    try:
        game_id = int(data["game_id"])
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Missing or invalid fields"}), 400
    gid, turn, board = load_game_state(game_id)
    if gid is None:
        return jsonify({"error": "Game not found"}), 404
    stack = history.get(game_id) or []
    if not stack:
        return jsonify({"error": "Nothing to undo"}), 400
    snap = stack.pop()
    write_board(snap["board"], game_id)
    db_connector.update_game(snap["turn"], game_id)
    if snap["locked"] is None:
        chain_lock.pop(game_id, None)
    else:
        chain_lock[game_id] = snap["locked"]
    return jsonify(state_payload(game_id, snap["board"], snap["turn"]))

@app.route("/")
def index():
    return send_from_directory(os.path.dirname(os.path.abspath(__file__)), "page.html")

@app.route("/api/new_game", methods=["POST"])
def new_game():
    try:
        game_id = db_connector.save_game(1)
        board = check_logic.start_board()
        for idx, p in enumerate(board):
            r, c = divmod(idx, N)
            db_connector.save_cells(r, c, p.color, game_id, p.king)
        return jsonify(state_payload(game_id, board, 1))
    except Exception as exc:
        return jsonify({"error": f"Could not create game: {exc}"}), 500

@app.route("/api/load_game/<int:game_id>")
def load_game(game_id):
    gid, turn, board = load_game_state(game_id)
    if gid is None:
        return jsonify({"error": "Game not found"}), 404
    return jsonify(state_payload(gid, board, turn))

@app.route("/api/games")
def list_games():
    try:
        return jsonify({"games": db_connector.fetch_game_id()})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

@app.route("/api/move", methods=["POST"])
def make_move():
    data = request.get_json(silent=True) or {}
    try:
        game_id = int(data["game_id"])
        from_row = int(data["from_row"])
        from_col = int(data["from_col"])
        to_row = int(data["to_row"])
        to_col = int(data["to_col"])
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Missing or invalid fields"}), 400
    for v in (from_row, from_col, to_row, to_col):
        if not (0 <= v <= LAST):
            return jsonify({"error": "Coordinates out of range"}), 400
    gid, turn, board = load_game_state(game_id)
    if gid is None:
        return jsonify({"error": "Game not found"}), 404
    player = turn
    locked = chain_lock.get(game_id)
    start_idx = from_row * N + from_col
    end_idx = to_row * N + to_col
    if start_idx == end_idx:
        return jsonify({"error": "Source and destination are the same"}), 400
    piece = board[start_idx]
    if piece.color != player:
        return jsonify({"error": "Not your piece"}), 400
    if locked is not None and start_idx != locked:
        return jsonify({"error": "Continue capture with the same piece"}), 400
    dc = to_col - from_col
    dr = to_row - from_row
    if abs(dc) != abs(dr):
        return jsonify({"error": "Moves must be diagonal"}), 400
    priority = find_priority_captures(player, board)
    if abs(dc) == 1:
        if locked is not None:
            return jsonify({"error": "You must continue capturing"}), 400
        if priority:
            return jsonify({"error": "You must capture if possible"}), 400
        if not piece.king and dr != player:
            return jsonify({"error": "Pieces move forward only"}), 400
        if board[end_idx].color != 0:
            return jsonify({"error": "Cell occupied"}), 400
        save_snapshot(game_id, board, player)
        check_logic.move_piece(board, start_idx, dc, dr, game_id)
    elif abs(dc) == 2:
        if start_idx not in priority:
            return jsonify({"error": "Illegal capture move"}), 400
        if not piece.king and dr // 2 != player:
            return jsonify({"error": "Pieces capture forward only"}), 400
        mid_idx = (from_row + dr // 2) * N + (from_col + dc // 2)
        if board[mid_idx].color != -player:
            return jsonify({"error": "No opponent piece to capture"}), 400
        if board[end_idx].color != 0:
            return jsonify({"error": "Landing cell occupied"}), 400
        save_snapshot(game_id, board, player)
        check_logic.capture_move(board, start_idx, dc // 2, dr // 2, game_id)
    else:
        return jsonify({"error": "Invalid move distance"}), 400
    if abs(dc) == 2 and end_idx in find_priority_captures(player, board):
        chain_lock[game_id] = end_idx
        return jsonify(state_payload(game_id, board, player))
    chain_lock.pop(game_id, None)
    promote_kings(board, game_id)
    next_player = -player
    game_over = (not has_pieces(next_player, board)) or (not has_legal_moves(next_player, board))
    if game_over:
        db_connector.delete_game(game_id)
        return jsonify(state_payload(game_id, board, player, winner=player))
    db_connector.update_game(next_player, game_id)
    return jsonify(state_payload(game_id, board, next_player))
if __name__ == "__main__":
    app.run(debug=True, port=5000)