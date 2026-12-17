# HIIT Inter-Gym Competition Management System

## 1. Project Overview

The HIIT Inter-Gym Competition Management System is a Python-based application designed to help organise and manage fitness competitions between different gyms.

The system allows organisers to register gyms and athletes, create competitions, manage teams, record scores and view competition results.

The project was developed to demonstrate the use of Python programming concepts in a practical fitness competition environment.

## 2. Features

- Gym management
- Athlete registration and management
- Competition creation and management
- Team management
- Workout management
- Recording and updating athlete scores
- Viewing competition results
- Loading sample data
- JSON data storage
- Input validation and exception handling

## 3. Technologies Used

- Python
- Visual Studio Code
- JSON
- Pytest

## 4. Project Structure

```text
HIIT-inter-gym-event-system/
│
├── hiit_competition/
│   ├── models/
│   ├── services/
│   ├── storage/
│   └── utils/
│
├── tests/
│   └── test_team.py
│
├── data/
├── main.py
├── requirements.txt
├── README.md
└── test_data.json
```

## 5. Installation and Setup

1. Download or clone the project repository.
2. Open the project folder in Visual Studio Code.
3. Create and activate a virtual environment.

```bash
python -m venv .venv
```

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## 6. Running the Application

Run the following command from the main project directory:

```bash
python main.py
```

The application displays an interactive menu where users can select different management options.

## 7. Testing

The project uses Pytest to test important system functions.

Run the tests using:

```bash
python -m pytest -v
```

The current test suite contains three tests covering team creation, team membership and score management.

All three tests passed during testing.

## 8. Sample Data

The application includes sample data for demonstration purposes:

- 1 gym (Genesis Gym)
- 10 athletes
- 1 competition
- 10 athlete scores

Users can load the sample data through the application menu.

## 9. Python Concepts Demonstrated

The project demonstrates:

- Object-oriented programming and classes
- Constructors and methods
- Encapsulation
- Conditional statements
- Loops and iteration
- Lists and data handling
- Functions and modular programming
- File handling using JSON
- Exception handling
- Documentation strings (docstrings)
- Automated testing

## 10. Author

Developed as a Python programming project.
# HIIT_INTERGYM_EVENTMANAGEMENTSYSTEM
