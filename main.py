from core.tables import create_tables
from crud.user import register_user, login_user
from crud.debt import add_debt, view_debts, reduce_debt

create_tables()

choice = input(" 1. Register\n 2. Login\n 3. Exit\n Choose:\n ")

if choice == "1":
    email = input(" Enter your email:\n ")
    password = input(" Enter your password:\n ")
    register_user(email, password)

elif choice == "2":
    email = input(" Enter your email:\n ")
    password = input(" Enter your password:\n ")
    from core.db import cursor
    login_user(email, password)

    cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
    user_id = login_user(email, password)
    if not user_id:
        exit()

    while True:
        kod=input(" 1. Add debt\n 2. View debts\n 3. Pay/Reduce debt\n 4. Exit\n Choose:\n ")
        if kod=="1":
            person_name = input(" Person name:\n ")
            try:
                amount = float(input(" Amount:\n "))
            except ValueError:
                print("Please enter a valid number!")
                continue
            debt_type = input(" Type (given/taken):\n ")
            add_debt(user_id, person_name, amount, debt_type)
        elif kod=="2":
            view_debts(user_id)
        elif kod=="3":
            view_debts(user_id)
            debt_id = int(input(" Enter debt ID:\n "))
            paid_amount = float(input(" Enter paid amount:\n "))
            reduce_debt(user_id, debt_id, paid_amount)

        elif kod=="4":
            print("Logged out")
            break

elif choice == "3":
    exit()

else:
    print(" Invalid input.\n ")


# from core.db import cursor
# cursor.execute("SELECT * FROM users")
# print(cursor.fetchall())

# from core.db import cursor
#
# cursor.execute("SELECT * FROM users")
# print(cursor.fetchall())
