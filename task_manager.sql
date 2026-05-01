CREATE DATABASE IF NOT EXISTS task_manager;

USE task_manager;

CREATE TABLE IF NOT EXISTS tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    project VARCHAR(255),
    description TEXT,
    deadline DATE,
    status VARCHAR(20),
    created DATE,
    priority ENUM('High', 'Medium', 'Low'),
    category ENUM('Work', 'Personal')
);
