#!/bin/bash
# Script to drop and create database - chapter 23 style

echo "Dropping and creating expense_tracker database..."
mysql < create_database.sql
mysql < create_tables.sql
echo "Done. Database ready."
