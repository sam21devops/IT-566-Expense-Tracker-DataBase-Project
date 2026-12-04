# persistence layer - trying to fix category linking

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
        except FileNotFoundError:
            return []
        except Exception as e:
            print("Error loading file:", e)
            return []

class ExpenseDAO:
    def __init__(self, db_conn):
        self.db = db_conn
    
    def add_expense(self, amount, date, category_name, description=""):
        try:
            cursor = self.db.connection.cursor()
            # first get or create category
            cursor.execute("SELECT id FROM categories WHERE name = %s", (category_name,))
            result = cursor.fetchone()
            if result:
                cat_id = result[0]
            else:
                cursor.execute("INSERT INTO categories (name) VALUES (%s)", (category_name,))
                cat_id = cursor.lastrowid
            # now insert expense
            cursor.execute(
                "INSERT INTO expenses (amount, date, category_id, description) VALUES (%s, %s, %s, %s)",
                (float(amount), date, cat_id, description)
            )
            self.db.connection.commit()
            cursor.close()
            return True
        except Exception as e:
            print("DB error on add:", e)
            return False
    
    def get_all_expenses(self):
        try:
            cursor = self.db.connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT e.id, e.amount, e.date, c.name as category, e.description
                FROM expenses e
                LEFT JOIN categories c ON e.category_id = c.id
            """)
            rows = cursor.fetchall()
            cursor.close()
            return rows
        except Exception as e:
            print("DB error on get:", e)
            return []
