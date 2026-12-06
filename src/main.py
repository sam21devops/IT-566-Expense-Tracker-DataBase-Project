# main entry point
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from expense_tracker.infrastructure_layer.db_config import Config, DatabaseConnection
from expense_tracker.service_layer.expense_service import ExpenseService
from expense_tracker.presentation_layer.console_ui import ConsoleUI

def main():
    print("Starting Expense Tracker...")
    config = Config()
    db_conn = DatabaseConnection(config)
    connected = db_conn.connect()
    
    # ask user for save mode
    print("Choose save mode:")
    print("1. File only")
    print("2. Database only")
    print("3. Both")
    mode_choice = input("Enter 1,2, or 3: ")
    modes = {"1": "file", "2": "database", "3": "both"}
    save_mode = modes.get(mode_choice, "both")
    
    service = ExpenseService(save_mode, db_conn if connected else None)
    ui = ConsoleUI(service)
    ui.run()
    
    if connected:
        db_conn.close()

if __name__ == "__main__":
    main()
