import sys
sys.path.append(r"C:\SECRETS")
from SOMETHING_CRAZY import db_config
#the previous lines were for my implementation, yours is different and will simply use the file in the same folder
#from db_config import db_config
import mysql.connector
# pip install mysql-connector-python
import check_logic

DEBUG = False

def insert_into_db(database, insert_string, values):
    try:
        connection = mysql.connector.connect(**db_config) # ** "unrolls" the dictionary for us and sends in the key/value pairs to the function
        # for example "host": "localhost" becomes host="localhost" so this translates to mysql.connector.connect(host="localhost")
        # "unrolling" is used extensively in networking code as we "save" the connection settings and reuse them often in networking
        cursor = connection.cursor()
        values_substring = ", ".join(["%s"] * len(values)) # creates a string of "%s, %s, %s..." based on the number of values we are inserting
        sql = """
            INSERT INTO """ + database + " (" + insert_string + """)
            VALUES (""" + values_substring + """)
            """ # note the use of VALUES (%s...) this is a different way of formmating strings (insert man yelling at clouds meme)
        # we are forced to use this method because of the way mysql.connector works, it does not allow us to use f-strings or .format() for "sEcUrItY" reasons (I know a lazy developer when I see one)
        cursor.execute(sql, values)
        connection.commit()
        print("Saved to MySQL")
        return cursor.lastrowid
    except mysql.connector.Error as error:
        print("Database save failed.")
        print("Error:", error)
    finally:
        if "cursor" in locals():
            cursor.close()
        if "connection" in locals() and connection.is_connected():
            connection.close()

def save_game(turn):
    insert_string = "turn"
    values = [turn]
    return insert_into_db("game", insert_string, values)

def save_cells(cell_row, cell_column, color, game_id, king):
    insert_string = "cell_row, cell_column, color, game_id, king"
    values = (cell_row, cell_column, color, game_id, king)
    return insert_into_db("cells", insert_string, values)

def update_cell(cell_row, cell_column, color, game_id, king):
    try:
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()
        sql = """
            UPDATE cells SET color = """ + str(color) + """, king = """ + str(king) + """
            WHERE cell_row = """ + str(cell_row) + """ AND cell_column =
            """ + str(cell_column) + """ AND game_id = """ + str(game_id) + """
            """
        cursor.execute(sql)
        connection.commit()
        print("Update cell in MySQL")
        return cursor.lastrowid
    except mysql.connector.Error as error:
        print("Database update failed.")
        print("Error:", error)
    finally:
        if "cursor" in locals():
            cursor.close()
        if "connection" in locals() and connection.is_connected():
            connection.close()

def update_game(turn, game_id):
    try:
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()
        sql = """
            UPDATE game SET turn = """ + str(turn) + """
            WHERE id = """ + str(game_id) + """
            """
        cursor.execute(sql)
        connection.commit()
        print("Update cell in MySQL")
        return cursor.lastrowid
    except mysql.connector.Error as error:
        print("Database update failed.")
        print("Error:", error)
    finally:
        if "cursor" in locals():
            cursor.close()
        if "connection" in locals() and connection.is_connected():
            connection.close()

def delete_game(game_id):
    try:
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()
        sql = """
            DELETE FROM game
            WHERE id = """ + str(game_id) + """
            """
        cursor.execute(sql)
        connection.commit()
        print("Update cell in MySQL")
        return cursor.lastrowid
    except mysql.connector.Error as error:
        print("Database update failed.")
        print("Error:", error)
    finally:
        if "cursor" in locals():
            cursor.close()
        if "connection" in locals() and connection.is_connected():
            connection.close()

def get_game(game_id):
    try:
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()
        sql = """
            SELECT * FROM game
            WHERE id = """ + str(game_id) + """
            """
        cursor.execute(sql)
        raw_all_games = cursor.fetchall()
        for game in raw_all_games:
            if DEBUG:
                print(game)
            this_game_id = game[0]
            this_turn = game[1]
        cursor.execute(f"""SELECT * FROM cells WHERE game_id = {game_id}""")
        raw_all_cells = cursor.fetchall()
        proposed_board = {}
        for cell in raw_all_cells:
            this_index = check_logic.xy_to_num(cell[2], cell[1])
            proposed_board[this_index] = check_logic.piece(cell[3])
            proposed_board[this_index].king = cell[5]
        game_board = []
        for number in range(len(raw_all_cells)):
            game_board.append(proposed_board[number])
        print("Load from MySQL")
        return this_game_id, this_turn, game_board
    except mysql.connector.Error as error:
        print("Database load failed.")
        print("Error:", error)
    finally:
        if "cursor" in locals():
            cursor.close()
        if "connection" in locals() and connection.is_connected():
            connection.close()

def fetch_game_id():
    try:
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()
        sql = """
            SELECT * FROM game
            """
        cursor.execute(sql)
        raw_all_games = cursor.fetchall()
        output = []
        for game in raw_all_games:
            if DEBUG:
                print(game)
            output.append(game[0])
        print("Load from MySQL")
        return output
    except mysql.connector.Error as error:
        print("Database load failed.")
        print("Error:", error)
    finally:
        if "cursor" in locals():
            cursor.close()
        if "connection" in locals() and connection.is_connected():
            connection.close()

if __name__ == "__main__":
    get_game(2)