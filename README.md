# Employee Management System

## Description
The Employee Management System is a desktop application built using Python and Tkinter. It allows organizations to manage their employee records efficiently. The application provides features to add, display, promote, and remove employees, with all data stored in an SQLite database.

## Features
- **Add Employee**: Add new employees with details like name, email, position, salary, and date of joining.
- **Display Employees**: View all employee records in a tabular format.
- **Promote Employee**: Update an employee's position and salary.
- **Remove Employee**: Delete an employee's record from the database.

## Requirements
- Python 3.x
- Tkinter (comes pre-installed with Python)
- SQLite (comes pre-installed with Python)

## Installation
1. Clone this repository or download the source code.
2. Install the required dependencies using the `requirements.txt` file:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python main.py
   ```

## Usage
1. Launch the application.
2. Use the buttons on the main window to navigate through the features:
   - **Add Employee**: Opens a form to add a new employee.
   - **Display Employees**: Displays all employee records.
   - **Promote Employee**: Search and update an employee's position and salary.
   - **Remove Employee**: Search and delete an employee's record.

## Database
The application uses SQLite for data storage. The database file `employees.db` is created automatically in the working directory if it does not exist.

## Author
Developed by Sandip Gupta.

## License
This project is licensed under the MIT License. See the LICENSE file for details.
