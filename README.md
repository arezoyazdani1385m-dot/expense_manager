# Expense Manager

A simple personal expense management system built with Python and MariaDB.

This project allows users to manage their personal expenses through a command-line interface.

## Features

- View all expenses
- Add a new expense
- Edit an existing expense
- Delete an expense
- Store expense data in a MariaDB database

## Technologies Used

- Python
- MariaDB
- PyMySQL
- python-dotenv
- Git and GitHub

## Installation & Setup

1. Clone the repository:

```bash
git@github.com:arezoyazdani1385m-dot/expense_manager.git
```

2. Install the required libraries:

```bash
pip install pymysql python-dotenv
```

3. Create a `.env` file and configure your database settings.

4. Run the program:

```bash
python database.py
```

## Database Configuration

Make sure MariaDB is running and the `expense_manager` database has been created before running the program.

Configure your database credentials in the `.env` file.

**Note:** The `.env` file contains sensitive information and should not be uploaded to GitHub.