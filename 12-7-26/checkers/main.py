import check_logic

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
            if char != -1:
                this_string += " "
            this_string += str(char)
            print_string += f"{this_string},"
        print(print_string)

if __name__ == "__main__":
    if "y" in input("Would you like to load a game from the database? y/n\n").lower():
        # TODO add game load logic here
        pass
    else:
        game_board = check_logic.start_board()
        current_turn = 1
    while True:
        print_board(game_board)
        priority = check_logic.check_for_priority_capture(current_turn, game_board)
        if not priority:
            moveable_piece = []
            for index, cell in enumerate(game_board):
                if cell == current_turn:
                    moveable_piece.append(index)
        else:
            moveable_piece = priority
        valid_checker = []
        for index in moveable_piece:
            print(check_logic.num_to_xy(index))
            valid_checker.append(check_logic.num_to_xy(index))
        chosen_piece = get_xy_coord("Choose a piece given above, enter only the numerical values shown", valid_checker)
        if priority:
            # TODO add fancy logic to check which direction the chosen piece can move to capture pieces, if only one move then just move the piece
            pass
        else:
            # TODO similar to above, but without needing to check for pieces that need to be captured
            pass