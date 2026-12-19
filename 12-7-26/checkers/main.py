import check_logic
import db_connector

def get_input(prompt, type_converter):
    while True:
        try:
            return type_converter(input(f"{prompt}\n"))
        except:
            print(f"Please enter a valid value of the type {type_converter}")

def validate_input(prompt, validation_list, type_converter=str):
    while True:
        proposed_output = get_input(prompt, type_converter)
        if proposed_output in validation_list:
            return proposed_output
        else: print(f"That is not a valid entry, please select a value from {validation_list}")

def get_xy_coord(prompt, validation_list):
    while True:
        proposed_output = get_input(prompt, tuple)
        this_check = (int(proposed_output[0]), int(proposed_output[1]))
        if this_check in validation_list:
            return this_check
        else: print(f"That is not a valid entry, please select a value from {validation_list}")

def print_board(game_board):
    for row in range(8):
        print_string = ""
        for char in game_board[row * 8: (row + 1) * 8]:
            this_string = ""
            if char.color != -1:
                this_string += " "
            this_string += str(char)
            print_string += f"{this_string},"
        print(print_string)

if __name__ == "__main__":
    if "y" in input("Would you like to load a game from the database? y/n\n").lower():
        game_ids = db_connector.fetch_game_id()
        for this_id in game_ids:
            print(this_id)
        chosen_game = validate_input("Please choose a game id from above", game_ids, int)
        game_id, current_turn, game_board = db_connector.get_game(chosen_game)
    else:
        game_board = check_logic.start_board()
        current_turn = 1
        game_id = db_connector.save_game(current_turn)
        for index, this_cell in enumerate(game_board):
            game_saver = []
            this_x, this_y = check_logic.num_to_xy(index)
            game_saver.append(this_y)
            game_saver.append(this_x)
            game_saver.append(this_cell.color)
            game_saver.append(game_id)
            game_saver.append(this_cell.king)
            db_connector.save_cells(*game_saver)
    while True:
        print_board(game_board)
        priority = check_logic.check_for_priority_capture(current_turn, game_board)
        if not priority:
            moveable_piece = set()
            for index, cell in enumerate(game_board):
                if cell.color == current_turn:
                    for x in [-1, 1]:
                        check_x = (index % check_logic.ROW_SIZE) + x
                        if 0 <= check_x <= check_logic.CODE_ROW_MAX:
                            for y in [-1, 1]:
                                check_y = check_logic.add_y(index, y)
                                if (0 <= check_y <= check_logic.MAX_INDEX) and (y == current_turn or cell.king):
                                    if not game_board[check_logic.add_xy(index, x, y)].color:
                                        moveable_piece.add(index)
        else:
            moveable_piece = priority
        valid_checker = []
        for index in moveable_piece:
            print(check_logic.num_to_xy(index))
            valid_checker.append(check_logic.num_to_xy(index))
        chosen_piece = get_xy_coord("Choose a piece given above, enter only the numerical values shown", valid_checker)
        if priority:
            while True:
                possible_moves = []
                # chosen_index = check_logic.xy_to_num(chosen_piece[0], chosen_piece[1])
                for x in [-1, 1]:
                    check_x = chosen_piece[0] + x
                    if 0 <= check_x <= check_logic.CODE_ROW_MAX:
                        for y in [-1, 1]:
                            check_y = chosen_piece[1] + y
                            if 0 <= check_y <= check_logic.CODE_ROW_MAX and (y == current_turn or game_board[check_logic.xy_to_num(chosen_piece[0], chosen_piece[1])].king):
                                if game_board[check_logic.xy_to_num(check_x, check_y)].color == -1 * current_turn:
                                    if 0 <= check_x + x <= check_logic.CODE_ROW_MAX and 0 <= check_y + y <= check_logic.CODE_ROW_MAX:
                                        possible_index = check_logic.xy_to_num((2 * x) + chosen_piece[0], (2 * y) + chosen_piece[1])
                                        if not game_board[possible_index].color:
                                            possible_moves.append(possible_index)
                move_x, move_y = chosen_piece
                chosen_piece = check_logic.xy_to_num(chosen_piece[0], chosen_piece[1])
                if len(possible_moves) == 0:
                    break
                if len(possible_moves) == 1:
                    chosen_move = possible_moves[0]
                else:
                    move_validation_list = []
                    for this_move in possible_moves:
                        move_validation_list.append(check_logic.num_to_xy(this_move))
                        print(check_logic.num_to_xy(this_move))
                    chosen_move = get_xy_coord("Choose a value from above for the chosen piece to move to", move_validation_list)
                    chosen_move = check_logic.xy_to_num(chosen_move[0], chosen_move[1])
                new_x, new_y = check_logic.num_to_xy(chosen_move)
                move_x = (new_x - move_x) // 2
                move_y = (new_y - move_y) // 2
                check_logic.capture_move(game_board, chosen_piece, move_x, move_y, game_id)
                moved_piece = game_board[chosen_piece]
                chosen_piece = check_logic.num_to_xy(check_logic.add_xy(chosen_piece, move_x * 2, move_y * 2))
                if (chosen_piece[1] == 0 and moved_piece.color == -1) or (chosen_piece[1] == check_logic.CODE_ROW_MAX and moved_piece.color == 1):
                    moved_piece.king = True
            game_over = True
            for this_piece in game_board:
                if this_piece.color != current_turn:
                    game_over = False
                    break
            if game_over:
                break
        else:
            # chosen_piece = check_logic.xy_to_num(chosen_piece[0], chosen_piece[1])
            possible_moves = []
            for x in [-1, 1]:
                check_x = chosen_piece[0] + x
                if 0 <= check_x <= check_logic.CODE_ROW_MAX:
                    for y in [-1, 1]:
                        check_y = chosen_piece[1] + y
                        if 0 <= check_y <= check_logic.CODE_ROW_MAX and (y == current_turn or game_board[check_logic.xy_to_num(chosen_piece[0], chosen_piece[1])].king):
                            this_possible_move = check_logic.xy_to_num(check_x, check_y)
                            if not game_board[this_possible_move].color:
                                possible_moves.append(this_possible_move)
            if len(possible_moves) == 1:
                chosen_move = possible_moves[0]
            else:
                move_validation_list = []
                for this_move in possible_moves:
                    move_validation_list.append(check_logic.num_to_xy(this_move))
                    print(check_logic.num_to_xy(this_move))
                chosen_move = get_xy_coord("Choose a value from above for the chosen piece to move to", move_validation_list)
                chosen_move = check_logic.xy_to_num(chosen_move[0], chosen_move[1])
            new_x, new_y = check_logic.num_to_xy(chosen_move)
            move_x = (new_x - chosen_piece[0])
            move_y = (new_y - chosen_piece[1])
            moved_piece = game_board[check_logic.xy_to_num(chosen_piece[0], chosen_piece[1])]
            check_logic.move_piece(game_board, check_logic.xy_to_num(chosen_piece[0], chosen_piece[1]), move_x, move_y, game_id)
            if (new_y == 0 and moved_piece.color == -1) or (new_y == check_logic.CODE_ROW_MAX and moved_piece.color == 1):
                moved_piece.king = True
        current_turn = -1 * current_turn
        db_connector.update_game(current_turn, game_id)
    print(f"Game over. {current_turn} wins!")
    db_connector.delete_game(game_id)