CREATE DATABASE IF NOT EXISTS week2_student_project;

USE week2_student_project;

CREATE TABLE IF NOT EXISTS game (
    id INT AUTO_INCREMENT PRIMARY KEY,
    turn INT NOT NULL
);

CREATE TABLE IF NOT EXISTS cells (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cell_row INT NOT NULL,
    cell_column INT NOT NULL,
    color INT,
    game_id INT,
    king BOOL,
    FOREIGN KEY (game_id) REFERENCES game(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    UNIQUE (game_id, cell_row, cell_column)
);