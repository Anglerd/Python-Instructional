import db_connector

ROW_SIZE = 8
CODE_ROW_MAX = ROW_SIZE - 1
MAX_INDEX = ROW_SIZE * ROW_SIZE - 1

class piece():
    def __init__(self, color):
        self.color = color
        self.king = False

    def set_king(self):
        self.king = True

    def __str__(self):
        return str(self.color)

def num_to_xy(num):
    out_x = num % ROW_SIZE
    out_y = num // ROW_SIZE
    return out_x, out_y

def xy_to_num(x, y):
    if x > CODE_ROW_MAX:
        print(f"x {x} out of range, please use a value of 0 to {CODE_ROW_MAX}")
    if y > CODE_ROW_MAX:
        print(f"y {y} out of range, please use a value of 0 to {CODE_ROW_MAX}")
    return y * ROW_SIZE + x

def add_y(num, y):
    proposed_val = y * ROW_SIZE + num
    # if not (0 <= proposed_val < MAX_INDEX):
        # print(f"adding {y * ROW_SIZE} ({y} * {ROW_SIZE}) to {num} would have the reference be out of range")
    return proposed_val

def add_x(num, x):
    proposed_val = x + num
    # check_num = (num % ROW_SIZE) + x
    # if not (0 <= check_num <= CODE_ROW_MAX):
        # print(f"adding {x} to {num} would have the reference be out of range (new x={check_num})")
    return proposed_val

def add_xy(num, x, y):
    return add_y(add_x(num, x), y)

def move_piece(game_board, start_num, x, y, game_id):
    if abs(x) != abs(y):
        print("Attempted to move a piece in an illegal way (x != y)")
        return
    this_piece = game_board[start_num]
    if this_piece.color == 0:
        print(f"Attempted to move a null piece")
        return
    new_cell = add_xy(start_num, x, y)
    if game_board[new_cell].color != 0:
        print(f"Attempted to move a piece to a cell that is already occupied")
        return
    game_board[new_cell] = this_piece
    game_board[start_num] = piece(0)
    x, y = num_to_xy(start_num)
    db_connector.update_cell(y, x, 0, game_id, False)
    x, y = num_to_xy(new_cell)
    db_connector.update_cell(y, x, this_piece.color, game_id, this_piece.king)

def check_move(game_board, new_abs_x, new_abs_y):
    check_num = xy_to_num(new_abs_x, new_abs_y)
    return not game_board[check_num].color

def check_for_priority_capture(player, game_board):
    out_list = set()
    for index, cell in enumerate(game_board):
        if cell.color == player:
            for x in [-1, 1]:
                check_x = (index % ROW_SIZE) + x
                if 0 <= check_x <= CODE_ROW_MAX:
                    for y in [-1, 1]:
                        check_y = add_y(index, y)
                        if (0 <= check_y <= MAX_INDEX) and (y == player or cell.king):
                            if game_board[add_xy(index, x, y)].color == -1 * player:
                                x += x
                                y += y
                                check_x = (index % 8) + x
                                check_y = add_y(index, y)
                                if 0 <= check_x <= CODE_ROW_MAX and 0 <= check_y <= MAX_INDEX and not game_board[add_xy(index, x, y)].color:
                                    out_list.add(index)
    return out_list

def capture_move(game_board, start_num, x, y, game_id):
    """Moves a piece in the given x and y direction (use 1 or -1) and removes the opposing piece in the cell given by the x, y"""
    if game_board[start_num].color * -1 != game_board[add_xy(start_num, x, y)].color:
        print("Attempted an illegal capture")
        return
    inner_x = x + x
    inner_y = y + y
    check_x = (start_num % ROW_SIZE) + x
    check_y = add_y(start_num, y)
    if not (0 <= check_x <= CODE_ROW_MAX and 0 <= check_y <= MAX_INDEX):
        print("Attempted to capture a piece that would move the capture piece out of bounds")
    game_board[add_xy(start_num, x, y)] = piece(0)
    x , y = num_to_xy(add_xy(start_num, x, y))
    db_connector.update_cell(y, x, 0, game_id, False)
    move_piece(game_board, start_num, inner_x, inner_y, game_id)

def start_board():
    game_board = [piece(0)] * ROW_SIZE * ROW_SIZE
    for num in range(64):
        x, y = num_to_xy(num)
        if num // 8 < (ROW_SIZE // 2 - 1) and (x + y) % 2 == 0:
            game_board[num] = piece(1)
        elif num // 8 > (ROW_SIZE - (ROW_SIZE // 2)) and (x + y) % 2 == 0:
            game_board[num] = piece(-1)
    return game_board