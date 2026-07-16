import json


class Store_data:
    def write(record):
        with open("expense.json", "w") as file:
            json.dump(record, file)

    def read():
        with open("expense.json", "r") as file:
            return json.load(file)
