CREATE DATABASE IF NOT EXISTS student_task_manager;
USE student_task_manager;

CREATE TABLE IF NOT EXISTS students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    gender VARCHAR(20),
    mobile_number VARCHAR(20),
    email VARCHAR(100),
    course_name VARCHAR(100),
    admission_date DATE
);

CREATE TABLE IF NOT EXISTS attendance (
    attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    attendance_status VARCHAR(20) NOT NULL,
    remarks TEXT,
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);

CREATE TABLE IF NOT EXISTS task (
    task_id INT PRIMARY KEY AUTO_INCREMENT,
    task_name VARCHAR(100) NOT NULL,
    due_date DATE NOT NULL,
    task_description TEXT,
    maximum_mark DECIMAL(8,2) NOT NULL DEFAULT 0,
    task_maximum_mark DECIMAL(8,2) NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS student_task (
    student_task_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    task_id INT NOT NULL,
    marks_obtained DECIMAL(8,2),
    submission_date DATE,
    submission_status VARCHAR(50) NOT NULL DEFAULT 'Assigned',
    remarks TEXT,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (task_id) REFERENCES task(task_id)
);

CREATE TABLE IF NOT EXISTS users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    full_name VARCHAR(200) NOT NULL
);

INSERT IGNORE INTO users (username, password, full_name)
VALUES ('admin', 'admin123', 'System Administrator');
