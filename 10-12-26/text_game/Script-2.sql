CREATE database if not exists week2_student_project;
USE week2_student_project;

create table if not exists history (
	history_id INT auto_increment primary key,
	action VARCHAR(50) not null, -- whatever happened, this is only a single event with combat being a single event, i,e, no turns are recorded
	health_delta FLOAT
);

create table if not exists item (
	item_id INT auto_increment primary key,
	name VARCHAR(50),
	max_health FLOAT,
	attack FLOAT,
	defense FLOAT
);

create table if not exists people (
	people_id INT auto_increment primary key,
	name VARCHAR(255),
	max_health FLOAT,
	attack FLOAT,
	defense FLOAT,
	talk VARCHAR(255)
);

create table if not exists location (
	location_id INT auto_increment primary key,
	name VARCHAR(50) not null,
	people_id INT,
	item_id INT,
	trap FLOAT,
	heal FLOAT,
	save BOOL,
	connections VARCHAR(255),
	description VARCHAR(255),
	FOREIGN KEY (people_id) REFERENCES people(people_id) 
        ON DELETE CASCADE 
        ON UPDATE cascade,
	FOREIGN KEY (item_id) REFERENCES item(item_id) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
);

insert into item (
	attack,
	name
) values (
	1,
	"Blade of awesomeness"
);

insert into people (
	name,
	max_health,
	attack,
	defense,
	talk
) values (
	"George Romero",
	1000,
	100,
	100,
	"I'm gonna eat you"
);

insert into location (
	name,
	connections,
	description
) values (
	"foyer",
	"ballroom",
	"Large Chandelier"
);

insert into location (
	name,
	save,
	connections,
	heal,
	description
) values (
	"ballroom",
	true,
	"foyer,cantina,weapon room,throne room",
	50,
	"Nightgown"
);

insert into location (
	name,
	people_id,
	connections,
	description
) values (
	"cantina",
	1,
	"ballroom,weapon room",
	"You see a large zombie"
);

insert into location (
	name,
	item_id,
	connections,
	description
) values (
	"weapon room",
	1,
	"ballroom,cantina",
	"You feel a great presence on the floor"
);

insert into location (
	name,
	trap,
	connections,
	description
) values (
	"throne room",
	20,
	"ballroom",
	"Heavy is the head that wears the crown"
);

select * from item;
select * from people;
select * from history;
select * from location;


drop table item;
drop table people;
drop table location;
drop table history;