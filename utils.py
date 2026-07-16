from storage import Store_data
from logger import tracker


class Enter_data:
    def input_data():
        try:
            id = int(input("enter the id: "))
            amount = int(input("enter the investied amount: ").strip())
            category = input("enter the category: ").strip()
            description = input("enter the description of the amount: ").strip()
            date = input("enter the date: ").strip()
        except ValueError:
            print("invalid entry ")
            tracker.warning("Invalid entry of data!")

        old_book = Store_data.read()
        for x in old_book:
            if id == x["id"]:
                print("duplicate id")
                return Enter_data.input_data()

        record = {
            "id": id,
            "amount": amount,
            "category": category,
            "description": description,
            "date": date,
        }
        return record

    def edit_entry():
        try:
            choice = int(input("enter the id you change: "))
            return choice
        except ValueError:
            print("invalid input! ")
            tracker.warning("Invalid entry of data! ")
