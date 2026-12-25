CREATE database if not exists week2_student_project;
use week2_student_project;

create table if not exists minefield (
	id INT AUTO_INCREMENT PRIMARY KEY,
	difficulty VARCHAR(25) not null,
	num_row INT not null,
	num_column INT not NULL
);

create table if not exists cell (
	id INT auto_increment primary key,
	mine_row INT not null,
	mine_column INT not null,
	revealed BOOL,
	flagged BOOL,
	num_bomb INT check (num_bomb between 0 and 9),
	minefield_id INT,
	FOREIGN KEY (minefield_id) REFERENCES minefield(id) 
        ON DELETE CASCADE 
        ON UPDATE cascade,
    unique (minefield_id, mine_row, mine_column)
);

insert into minefield (
	difficulty,
	num_row,
	num_column
) values (
	"Test",
	1,
	1
);

select * from minefield;
select * from cell;

delete from minefield where true;
delete from cell where true;