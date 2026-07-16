class exception_handling:
    def enter_value():
        try:
            choice = int(input("enter your choice: ").strip())
            return choice
        except ValueError:
            print("invalid value entry ")

    def char_entry():
        try:
            choice = input("enter category to delete: ").strip()
            return choice
        except ValueError:
            print("invalid entry")
