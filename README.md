# Task Management System (SQLite)

## Project Overview
This project implements a simple task management system using SQLite.

The database contains users, tasks, and task statuses with proper relationships and constraints.

## 🛠️ Tech Stack
- Python
- SQLite
- Faker (for generating test data)


## Database Structure

### Users
- id (PK)
- fullname
- email (unique)

### Status
- id (PK)
- name (unique)

### Tasks
- id (PK)
- title
- description
- status_id (FK)
- user_id (FK, CASCADE delete)



## Features
- Relational database design
- Foreign keys with cascading delete
- Unique constraints
- Random data generation using Faker
- SQL queries for data manipulation and retrieval


## Queries Included
- Get tasks by user
- Get tasks by status
- Update task status
- Find users without tasks
- Insert new tasks
- Delete tasks
- Count tasks per status
- Join queries (users + tasks)

