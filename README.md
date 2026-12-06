# IT-566 Expense Tracker Database Version

Simple expense tracker with option to save to file or database.

## How to run
Need pipenv first. Using MAMP for MySQL.

```
pipenv install
./build.sh --setupdb   # run after starting MAMP MySQL
./build.sh --runmain
```

Or just:
```
pipenv run python3 src/main.py
```

## Features
- Add expense (amount, category, date, description)
- Show all expenses
- Filter by category
- Filter by date range
- Save to JSON file, MySQL database, or both
- Export to CSV
- Multi-layer OOP architecture (presentation, service, persistence, infrastructure)
- YAML config for DB connection
- build.sh script
- Database create/drop scripts

## Database
Tables: categories (id, name), expenses (id, amount, date, category_id FK, description)

Edit config/config.yaml for your MAMP settings (host, port, user, password).

Still learning. Fixed some bugs in filters and save modes.

## Project structure
Follows Chapter 9 baseline + layers from Chapter 23.
