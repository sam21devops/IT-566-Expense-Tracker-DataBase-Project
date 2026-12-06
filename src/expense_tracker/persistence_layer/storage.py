# persistence layer - handles data storage
import json
from expense_tracker.infrastructure_layer.db_config import DatabaseConnection

class FileStorage:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
    
    def save(self, expenses):
        with open(self.filename, 'w') as f:
            json.dump(expenses, f, indent=2)
        print("Saved to file")
    
    def load(self):
        try:
            with open(self.filename, 'r') as f:
                return json.load(f)
        except:
            return []

class ExpenseDAO:
    def __init__(self, db_conn):
        self.db = db_conn
    
    def add_expense(self, amount, date, category_name, description=""):
        # first get or create category
        cat_id = self._get_or_create_category(category_name)
        if not cat_id:
            return False
        cursor = self.db.connection.cursor()
        query = "INSERT INTO expenses (amount, date, category_id, description) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (amount, date, cat_id, description))
        self.db.connection.commit()
        cursor.close()
        return True
    
    def _get_or_create_category(self, name):
        cursor = self.db.connection.cursor()
        cursor.execute("SELECT id FROM categories WHERE name = %s", (name,))
        result = cursor.fetchone()
        if result:
            cat_id = result[0]
        else:
            cursor.execute("INSERT INTO categories (name) VALUES (%s)", (name,))
            self.db.connection.commit()
            cat_id = cursor.lastrowid
        cursor.close()
        return cat_id
    
    def get_all_expenses(self):
        cursor = self.db.connection.cursor(dictionary=True)
        query = """
        SELECT e.id, e.amount, e.date, c.name as category, e.description
        FROM expenses e
        JOIN categories c ON e.category_id = c.id
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        return rows
