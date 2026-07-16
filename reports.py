from storage import Store_data


def monthly_report():
    total_amount = 0
    old_data = Store_data.read()
    choice = input("enter the data: ").strip()

    for x in old_data:
        if x["date"].endswith(choice):
            print(f"{x['category']}   :    {x['amount']}")
            total_amount += x["amount"]

    print("---------------------------")
    print(f"the total spint amount: {total_amount} ")
