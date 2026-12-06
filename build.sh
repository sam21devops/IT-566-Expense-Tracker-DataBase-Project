#!/bin/bash
# build.sh for Expense Tracker - consolidates commands (Chapter 11)

SRC_DIR="src"
TESTS_DIR="tests"

echo "Expense Tracker Build Script"

check_tools() {
  echo "Checking tools..."
  command -v git >/dev/null || echo "git missing"
  command -v python3 >/dev/null || echo "python3 missing"
  command -v pipenv >/dev/null || echo "pipenv missing"
}

display_usage() {
  echo "Usage:"
  echo "  ./build.sh --help"
  echo "  ./build.sh --install"
  echo "  ./build.sh --runmain"
  echo "  ./build.sh --setupdb"
}

install() {
  echo "Installing packages with pipenv..."
  pipenv install
  pipenv install --dev
}

runmain() {
  echo "Running main..."
  pipenv run python3 $SRC_DIR/main.py
}

setupdb() {
  echo "Setting up database..."
  cd database
  chmod +x setup_database.sh drop_database.sh
  ./setup_database.sh
  cd ..
}

case "$1" in
  --help)
    display_usage
    ;;
  --install)
    install
    ;;
  --runmain)
    runmain
    ;;
  --setupdb)
    setupdb
    ;;
  *)
    check_tools
    display_usage
    ;;
esac
