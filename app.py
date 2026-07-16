from exception import exception_handling
from models import operations
from logger import tracker

print("---------------------------------")
print("    Welcome to Expense Tracker   ")
print("---------------------------------")

tracker.info("Application Started!")

while True:
    print("1 add item ")
    print("2 delete item ")
    print("3 edit item ")
    print("4 search item ")
    print("5 generate expense ")
    print("6 exit ")
    choice = exception_handling.enter_value()

    if choice == 1:
        operations.add_item()
    elif choice == 2:
        operations.delete_item()
    elif choice == 3:
        operations.edit_item()
    elif choice == 4:
        operations.search_item()
    elif choice == 5:
        operations.generat_summery()
    elif choice == 6:
        print("the execution is completed: ")
        tracker.info("Application exited by User!")
        break
    else:
        tracker.warning("Invalid Choice: ")
