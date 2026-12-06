#!/bin/bash
# drop database script
echo "Dropping expense_tracker..."
mysql -e "DROP DATABASE IF EXISTS expense_tracker;"
echo "Dropped."
