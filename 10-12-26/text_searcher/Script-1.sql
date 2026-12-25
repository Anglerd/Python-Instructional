CREATE database if not exists week2_student_project;
USE week2_student_project;

create table if not exists ffd ( -- fat_finger_dictionary
	ffd_id INT auto_increment primary key,
	replacements VARCHAR(10), -- possible replacement letters, limited to nearby characters on a keyboard
	base_letter VARCHAR(1) not null -- base letter to possibly be replaced
);

create table if not exists page_search (
	page_search_id INT auto_increment primary key,
	search_body VARCHAR(10000) not null, -- main body to search, e.x. the body of a webpage, the text in a wiki entry, etc.
	link VARCHAR(100) not null -- whatever link is required to get to the actual content that was searched for, e.x. URL or file location
);

insert into ffd (
	replacements,
	base_letter
) values (
	"wsa12!@",
	"q"
);

insert into page_search (
	search_body,
	link
) values (
	"some page to load, about apples",
	"NOT NULL"
);

select * from ffd;
select * from page_search;

drop table ffd;
drop table page_search;