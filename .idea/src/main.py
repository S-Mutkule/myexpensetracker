import json
from datetime import datetime
import csv

class ExpensesTracker:

    filename = "myExpenses.csv"

    def read_data_from_file(self, expenses):
        try:
            with open(self.filename, "r", newline='') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    expenses.append(row)
        except ValueError as ve:
            print("error", ve)

    def write_data_to_csv_file(self, expenses):
        if not expenses:
            return
        with open(self.filename, "w", newline='') as file:
            fieldnames = expenses[0].keys()
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(expenses)

    def validate_date_format(self, date_str):
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    def check_integer_validity(self, s):
        try:
            int(s)
            return True
        except ValueError:
            try:
                float(s)
                return True
            except ValueError:
                return False

    def take_user_input_expense(self, expenses):
        Amt = input("please enter expense amount: ")
        while not self.check_integer_validity(Amt):
            print("incorrect integer format entered.")
            Amt = input("please enter expense amount: ")
        Date = input("please enter expense date [YYYY-MM-DD]: ")
        while not self.validate_date_format(Date):
            print("incorrect format entered!")
            Date = input("please enter expense date [YYYY-MM-DD]:")
        category = input("Please enter Expense Category:")
        desc = input("please enter remarks if any: ")
        expense = {"Amt" : Amt, "Date" : Date, "Descrption" : desc}
        expenses.append(expense)

    def print_options(self):
        print("Enter an Option from 1 to 5 : \n"
              "1) Add New Expense\n"
              "2) Show All Expenses\n"
              "3) Track Budget\n"
              "4) Save Expenses\n"
              "5) Exit\n")

    def handle_budget_request(self, expenses):
        monthly_budget = input("Enter your budget : ")
        total_expense = 0.0
        for ex in expenses:
            total_expense += float(ex["Amt"])
        if total_expense > float(monthly_budget):
            print("You have exceeded your budget!")
        else:
            print("Remaining Budget: ", float(monthly_budget) - total_expense)
        print("Total Expendeiture till date : ", total_expense)

    def main(self):
        expenses = []
        self.read_data_from_file(expenses)
        while(True):
            self.print_options()
            option = input("enter your selection: ")
            match option:
                case "1":
                    self.take_user_input_expense(expenses)
                case "2":
                    for ex in expenses:
                        print(ex)
                case "3":
                    self.handle_budget_request(expenses)
                case "4":
                    try:
                        self.write_data_to_csv_file(expenses)
                        print("Data saved sucessfully!")
                    except csv.Error:
                        print("Error while saving the data to the file, please try again")
                case "5":
                    try:
                        self.write_data_to_csv_file(expenses)
                        print("Data saved sucessfully!")
                    except csv.Error:
                        print("Error while saving the data to the file, please try again")
                    break



if __name__ == "__main__":
    app = ExpensesTracker()
    app.main()
