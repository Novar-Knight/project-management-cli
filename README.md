# Project Management CLI Tool

 This is a simple command-line project management tool built with Python.  
 It allows admins to manage users, projects, and tasks directly from the terminal.

 ---

## Features

 - Create and manage users
 - Assign projects to users
 - Add tasks to projects
 - Mark tasks as completed
 - Persistent data storage using JSON
 - Clean CLI interface using argparse
 - Styled terminal output using rich

 ---

##  Project Structure
.
├── Classes
│   ├── base.py
│   ├── __init__.py
│   ├── project.py
│   ├── __pycache__
│   │   ├── base.cpython-311.pyc
│   │   ├── __init__.cpython-311.pyc
│   │   ├── project.cpython-311.pyc
│   │   ├── task.cpython-311.pyc
│   │   └── user.cpython-311.pyc
│   ├── task.py
│   └── user.py
├── data
│   └── database.json
├── main.py
├── README.md
├── requirements.txt
├── tests
│   ├── __pycache__
│   │   └── test_models.cpython-311-pytest-9.0.2.pyc
│   └── test_models.py
└── utils
    ├── __init__.py
    ├── __pycache__
    │   ├── __init__.cpython-311.pyc
    │   └── storage.cpython-311.pyc
    └── storage.py
   
## ⚙ Installation

### 1. Clone the repository

 ```bash
 git clone https://github.com/Novar-Knight/project-management-cli.git
 cd project-management-cli

### 2. Install dependencies:
 ```bash
   pip install -r requirements.txt

 ---
##  3. Usage

## Add a user:
 ```bash
   python3 main.py add-user --name "Your name" --email "Your email@email.com"

## List users:
 ```bash
   python3 main.py list-users

## Add a project:
 ```bash
   python3 main.py add-project --user "Your name" --title "Project name" --description "Python CLI Project" --due_date "DUE DATE"

## Add a task:
 ```bash
   python3 main.py add-task --project "CLI Tool" --title "Implement feature" --assigned_to "your name"

## Complete a task:
 ```bash
   python3 main.py complete-task --project "CLI Tool" --title "Implement feature"

 ---

## 4. Data Storage

 All data is automatically saved in:

   data/data.json

 The application loads existing data whenever it runs.

  ---

## 5. Technologies Used

 - Python 3
 - argparse
 - rich
 - tabulate
 - JSON

 ---

## 6. Learning Outcomes Demonstrated

 - Object-Oriented Programming (User → Projects → Tasks relationships)
 - One-to-many data modeling
 - CLI development with argparse subcommands
 - File persistence with JSON
 - Modular and reusable project structure

 ---

 Built for educational purposes.

