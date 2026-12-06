# presentation layer - console menu
import csv

class ConsoleUI:
    def __init__(self, service):
        self.service = service
    
    def run(self):
        print("Welcome To Expense Tracker Project")
        while True:
            print()
            print("1. Add expense")
            print("2. Show all expenses")
            print("3. Filter by category")
            print("4. Filter by date range")
            print("5. Change save mode (file/db/both)")
            print("6. Export to CSV")
            print("7. Exit")
            choice = input("Enter choice: ")
            
            if choice == "1":
                amount = input("Enter amount: ")
                category = input("Enter category: ")
                date = input("Enter date (YYYY-MM-DD): ")
                desc = input("Description (optional): ")
                self.service.add_expense(amount, category, date, desc)
            elif choice == "2":
                expenses = self.service.get_all()
                print("here are your expenses:")
                if not expenses:
                    print("no expenses yet")
                else:
                    for e in expenses:
                        if isinstance(e, dict):
                            print(e.get("date", ""), "-", e.get("category", ""), "-", e.get("amount", ""))
                        else:
                            print(e)
            elif choice == "3":
                cat = input("enter category to filter: ")
                expenses = self.service.get_all()
                print("filtered expenses:")
                found = False
                for e in expenses:
                    cat_name = e.get("category", "") if isinstance(e, dict) else ""
                    if cat_name.lower() == cat.lower():
                        print(e.get("date", ""), e.get("category", ""), e.get("amount", ""))
                        found = True
                if not found:
                    print("nothing found")
            elif choice == "4":
                start = input("start date (YYYY-MM-DD): ")
                end = input("end date (YYYY-MM-DD): ")
                expenses = self.service.get_all()
                print("expenses between", start, "and", end)
                found = False
                for e in expenses:
                    d = e.get("date", "") if isinstance(e, dict) else ""
                    if d >= start and d <= end:
                        print(d, e.get("category", ""), e.get("amount", ""))
                        found = True
                if not found:
                    print("nothing found in that range")
            elif choice == "5":
                mode = input("Enter mode (file, database, both): ")
                self.service.save_mode = mode
                print("Mode set to", mode)
            elif choice == "6":
                expenses = self.service.get_all()
                f = open("expenses.csv", "w", newline="")
                writer = csv.writer(f)
                writer.writerow(["date", "category", "amount"])
                for e in expenses:
                    if isinstance(e, dict):
                        writer.writerow([e.get("date"), e.get("category"), e.get("amount")])
                f.close()
                print("exported to expenses.csv")
            elif choice == "7":
                print("bye")
                break
            else:
                print("wrong choice try again")
