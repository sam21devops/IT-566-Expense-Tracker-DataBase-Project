#!/bin/bash
# simple build script for expense tracker

echo "Expense Tracker Build Script"

if [ "$1" = "--install" ]; then
    echo "Installing packages..."
    pipenv install
    pipenv install --dev
elif [ "$1" = "--run" ]; then
    echo "Running app..."
    pipenv run python src/main.py
elif [ "$1" = "--setup-db" ]; then
    echo "Setting up database (you need MAMP running)"
    bash database/setup_database.sh
elif [ "$1" = "--drop-db" ]; then
    echo "Dropping database"
    bash database/drop_database.sh
else
    echo "Usage:"
    echo "  ./build.sh --install"
    echo "  ./build.sh --run"
    echo "  ./build.sh --setup-db"
    echo "  ./build.sh --drop-db"
fi
