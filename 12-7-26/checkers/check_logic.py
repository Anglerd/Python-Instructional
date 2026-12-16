def num_to_xy(num):
    out_x = num % 8 # chessboard is always 8x8
    out_y = num // 8
    return out_x, out_y

def xy_to_num(x, y):
    if x > 7:
        print(f"x {x} out of range, please use a value of 0 to 7")
    if y > 7:
        print(f"y {y} out of range, please use a value of 0 to 7")
    return y * 8 + x

def add_y(num, y):
    proposed_val = y * 8 + num
    if not (0 <= proposed_val < 7 * 7): # TODO is it 7*7 or 8*8?
        print(f"adding {y * 8} ({y} * 8) to {num} would have the reference be out of range")
    return proposed_val

def add_x(num, x):
    proposed_val = x + num
    check_num = (num % 8) + x
    if not (0 <= check_num <= 7):
        print(f"adding {x} to {num} would have the reference be out of range (new x={check_num})")
    return proposed_val

def add_xy(num, x, y):
    return add_y(add_x(num, x), y)

def move_piece(game_board, start_num, x, y):
    if abs(x) != abs(y):
        print("Attempted to move a piece in an illegal way (x != y)")
        return
    this_color = game_board[start_num]
    if this_color == 0:
        print(f"Attempted to move a null piece")
        return
    new_cell = add_xy(start_num, x, y)
    if game_board[new_cell] != 0:
        print(f"Attempted to move a piece to a cell that is already occupied")
        return
    game_board[new_cell] = this_color
    game_board[start_num] = 0
    # TODO add board saving logic here

def check_for_priority_capture(player, game_board):
    out_list = set()
    for index, cell in enumerate(game_board):
        if cell == player:
            for x in [-1, 1]:
                check_x = (index % 8) + x
                if 0 <= check_x <= 7:
                    for y in [-1, 1]:
                        check_y = add_y(index, y)
                        if 0 <= check_y <= 7 * 7: # TODO same as 15
                            if game_board[add_xy(index, x, y)] == -1 * player:
                                x += x
                                y += y
                                check_x = (index % 8) + x
                                check_y = add_y(index, y)
                                if 0 <= check_x <= 7 and 0 <= check_y <= 7 * 7: # TODO same as 15
                                    out_list.add(index)
    return out_list

def capture_move(game_board, start_num, x, y):
    """Moves a piece in the given x and y direction (use 1 or -1) and removes the opposing piece in the cell given by the x, y"""
    if game_board[start_num] * -1 != game_board[add_xy(start_num, x, y)]:
        print("Attempted an illegal capture")
        return
    inner_x = x + x
    inner_y = y + y
    check_x = (start_num % 8) + x
    check_y = add_y(start_num, y)
    if not (0 <= check_x <= 7 and 0 <= check_y <= 7 * 7): # TODO same as 15
        print("Attempted to capture a piece that would move the capture piece out of bounds")
    game_board[add_xy(start_num, x, y)] = 0
    # TODO add board saving logic here
    move_piece(game_board, start_num, inner_x, inner_y)