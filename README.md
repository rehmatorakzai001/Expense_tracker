# Expense Tracker CLI

A simple command-line Expense Tracker built with Python that helps users record, manage, and summarize their daily expenses. The application stores expense records in a JSON file, supports editing and deleting entries, and generates monthly expense summaries.

## Features

- Add new expenses
- Delete existing expenses
- Edit expense details
- Search expenses by ID
- Generate monthly expense summary
- Store data permanently using JSON
- Log application activities
- Basic exception handling for invalid user input

## Project Structure

expense_tracker/
│
├── app.py              # Main application entry point
├── models.py           # Expense operations (CRUD)
├── storage.py          # Read/write JSON data
├── utils.py            # User input handling
├── reports.py          # Monthly expense reports
├── exception.py        # Exception handling functions
├── logger.py           # Logging configuration
├── expense.json        # Expense database
├── expense_log.log     # Log file
├── requirements.txt
└── README.md

## Technologies Used

- Python 3
- JSON
- Logging Module
- Object-Oriented Programming (OOP)

## How to Run

### Clone the repository

bash
git clone https://github.com/YOUR_USERNAME/expense-tracker-cli.git


### Navigate to the project

bash
cd expense-tracker-cli


### Install dependencies

bash
pip install -r requirements.txt


### Run the application

bash
python app.py

## Menu

1. Add Item
2. Delete Item
3. Edit Item
4. Search Item
5. Generate Expense Summary
6. Exit

## Learning Objectives

This project helped me practice:

- Python Programming
- Object-Oriented Programming
- File Handling
- JSON Data Storage
- Logging
- Exception Handling
- Project Organization
- Modular Programming

## Future Improvements

- Unit testing using pytest
- SQLite database support
- Expense categories with filters
- CSV and Excel export
- Data visualization
- Budget tracking
- User authentication
- Better error handling
- Interactive command-line interface

## Author

Rehmat Ullah

AI Graduate | Python Developer | Future AI SaaS Founder