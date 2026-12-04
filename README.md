
# Lab Equipment Loan System

## Project Overview

This project is a Lab Equipment Loan System developed in Python for the UFP0007 Software Development module.

The system allows users to manage laboratory equipment, register loans, return equipment and identify overdue loans.

## Main Features

- Add new equipment
- View registered equipment
- Search equipment by ID
- Update equipment names
- Borrow and return equipment
- Record borrower information
- Track loan dates and due dates
- Identify overdue loans
- Save and load data using CSV files
- Input validation and exception handling

## Object-Oriented Programming

The project uses three main classes:

- Equipment: Parent class containing common equipment attributes and methods.
- Laptop: Child class containing laptop brand information.
- ArduinoKit: Child class containing Arduino board information.

The program demonstrates encapsulation, inheritance and polymorphism.

## Project Files

- main.py: Main program and menu operations.
- equipment.py: Equipment classes and methods.
- test_equipment.py: Automated tests.
- equipment.csv: Generated equipment records.
- loans.csv: Generated loan records.
- .gitignore: Excludes generated data and Python cache files.

## How to Run

Make sure Python 3 is installed.

Open the project folder in Visual Studio Code and run:

```bash
python main.py
```

Choose an option from the menu to use the system.

## Testing

To run the automated tests:

```bash
python test_equipment.py
```

Eight automated tests were completed successfully. Manual testing was also carried out for equipment management, borrowing, returning, overdue loans and CSV storage.

## Data Storage

The system uses CSV files to store equipment and loan records permanently. These files are generated automatically and excluded from GitHub to protect borrower information.

## Limitations

The current system uses a seven-day loan period and a text-based interface. File error handling is basic.

## Future Improvements

- Graphical user interface
- User authentication
- Custom loan periods
- Automatic overdue reminders
- Database storage

## Student Information

Student ID: M01144882

Module: UFP0007 

Programme: UKFP - Computer Science
