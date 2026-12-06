# service layer - fixed to handle both modes better
from expense_tracker.persistence_layer.storage import FileStorage, ExpenseDAO

class ExpenseService:
    def __init__(self, save_mode="both", db_conn=None):
        self.save_mode = save_mode  # "file", "database", "both"
        self.file_storage = FileStorage()
        self.dao = ExpenseDAO(db_conn) if db_conn else None
        self.expenses = []
        if save_mode in ["file", "both"]:
            self.expenses = self.file_storage.load()
        # if database, we load on get_all
    
    def add_expense(self, amount, category, date, description=""):
        expense = {"amount": amount, "category": category, "date": date, "description": description}
        self.expenses.append(expense)
        
        if self.save_mode in ["file", "both"]:
            self.file_storage.save(self.expenses)
        
        if self.save_mode in ["database", "both"] and self.dao:
            success = self.dao.add_expense(amount, date, category, description)
            if not success:
                print("warning: failed to save to database")
        
        print("expense added!!")
    
    def get_all(self):
        if self.save_mode in ["database", "both"] and self.dao:
            db_expenses = self.dao.get_all_expenses()
            # convert to dicts if needed
            return db_expenses if db_expenses else self.expenses
        return self.expenses
