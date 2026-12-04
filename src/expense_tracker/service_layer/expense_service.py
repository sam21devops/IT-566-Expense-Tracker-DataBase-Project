# service layer - better handling of database load

from expense_tracker.persistence_layer.storage import FileStorage, ExpenseDAO

class ExpenseService:
    def __init__(self, save_mode="both", db_conn=None):
        self.save_mode = save_mode
        self.file_storage = FileStorage()
        self.dao = ExpenseDAO(db_conn) if db_conn else None
        self.expenses = []
        self.load_initial()
    
    def load_initial(self):
        if self.save_mode in ["file", "both"]:
            self.expenses = self.file_storage.load()
        if self.save_mode in ["database", "both"] and self.dao:
            db_list = self.dao.get_all_expenses()
            # merge or replace? for now just print count
            print("loaded", len(db_list), "from database")
            if self.save_mode == "database":
                self.expenses = db_list
    
    def add_expense(self, amount, category, date, description=""):
        expense = {
            "amount": amount,
            "category": category,
            "date": date,
            "description": description
        }
        self.expenses.append(expense)
        
        if self.save_mode in ["file", "both"]:
            self.file_storage.save(self.expenses)
        
        if self.save_mode in ["database", "both"] and self.dao:
            success = self.dao.add_expense(amount, date, category, description)
            if not success:
                print("warning: failed to save to database")
        
        print("expense added!!")
    
    def get_all(self):
        if self.save_mode == "database" and self.dao:
            return self.dao.get_all_expenses()
        return self.expenses
    
    def filter_by_category(self, category):
        all_exp = self.get_all()
        return [e for e in all_exp if str(e.get("category", "")).lower() == category.lower()]
    
    def filter_by_date(self, start, end):
        all_exp = self.get_all()
        return [e for e in all_exp if start <= str(e.get("date", "")) <= end]
