from utils import Enter_data
from storage import Store_data
from exception import exception_handling
from reports import monthly_report
from logger import tracker


class operations:
    def add_item():
        old_file = Store_data.read()
        new_data = Enter_data.input_data()

        old_file.append(new_data)
        Store_data.write(old_file)
        print("item added! ")
        tracker.info(
            f"the item {new_data.get('id')} : {new_data.get('category')} is add successfully! "
        )

    def delete_item():
        old_file = Store_data.read()
        choice = exception_handling.char_entry()
        new_record = []
        removed = False
        for x in old_file:
            if x["category"] != choice:
                new_record.append(x)
                removed = True
            

        if removed:
            Store_data.write(new_record)
            print("removed successfully ")
            tracker.info("Item deleted successfully!")
        else:
            print("not found or not removed ")
            tracker.warning("Item not found!")

    def edit_item():
        old_data = Store_data.read()
        choice = Enter_data.edit_entry()
        found = False
        for x in old_data:
            if x["id"] == choice:
                print("the record is founded! ")
                x["amount"] = int(input("enter new amount ").strip())
                x["category"] = input("enter new category: ").strip()
                x["description"] = input("enter new discription ").strip()
                x["date"] = input("enter date ")
                found = True
                break
        if found:
            Store_data.write(old_data)
            print("the item changed succussful")
            tracker.info(f"Item {choice} is modified successfully! ")
        else:
            print("not changed or found")
            tracker.warning(f"fInput id : {choice} is not found!")

    def search_item():
        old_data = Store_data.read()
        choice = exception_handling.enter_value()
        found = False
        for x in old_data:
            if x["id"] == choice:
                print("the item is founded")
                print(
                    f"the founded item {x['id']}, {x['amount']}, {x['category']}, {x['description']}, {x['date']}"
                )

                found = True
        if found:
            print("the item is found")
            tracker.info("item founded")
        else:
            print("item not exist")
            tracker.warning("item not found")

    def generat_summery():
        monthly_report()
