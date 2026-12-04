create database student_task_manager;

use student_task_manager;

create table students
(
student_id int primary key auto_increment,
first_name varchar(100),
last_name varchar(100),
gender varchar(20),
mobile_number varchar(20),
email varchar(100),
course_name varchar(100),
admission_date date
);

insert into students
(
first_name,
last_name,
gender,
mobile_number,
email,
course_name,
admission_date
)
values
(
'Pranav',
'Mali',
'Male',
'9767261234',
'pranavmali@test.com',
'python',
CURDATE()
);

select * from students;

USE student_task_manager;

CREATE TABLE attendence
(
	attendence_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    attendence_date DATE,
    attendence_status VARCHAR(20),
    FOREIGN KEY(student_id)
    REFERENCES students(student_id)
    );
    
    describe attendence;
    
    alter table attendence
    ADD COLUMN remarks TEXT;
    
    SELECT
		students.first_name,
        students.last_name,
        attendence.attendence_date,
        attendence.attendence_status
	FROM attendence
    INNER JOIN students
    ON attendence.student_id=students.student_id;
    
SELECT 
    *
FROM
    task;

USE student_task_manager;

CREATE TABLE task (
    task_id INT PRIMARY KEY AUTO_INCREMENT,
    task_name VARCHAR(100),
    due_date DATETIME,
    task_maximum_mark INT NOT NULL DEFAULT 100,
    task_discription TEXT
);
    
    ALTER TABLE task
ADD COLUMN due_date DATETIME;

SHOW COLUMNS FROM task;
    

    
    show tables;

DESCRIBE task;

CREATE TABLE student_task
(
    student_task_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    task_id INT,
    marks_obtained INT,
    submission_date DATE,
    submission_status VARCHAR(50),
    remarks text,
    FOREIGN KEY (student_id)
    REFERENCES students(student_id),
    FOREIGN KEY (task_id)
    REFERENCES task(task_id)
);

show tables;

describe student_task;

DESC task;

CREATE TABLE users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    full_name VARCHAR(200) NOT NULL
);

INSERT INTO users (username, password, full_name)
VALUES ('admin', 'admin123', 'System Administrator');




