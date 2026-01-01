from core.db import cursor, connection

def add_debt(user_id, person_name, amount, debt_type):
    if not person_name or not amount or not debt_type:
        print("All fields are required!")
        return

    cursor.execute(
        "INSERT INTO debts (user_id, person_name, amount, type) VALUES (?, ?, ?, ?)",
        (user_id, person_name, amount, debt_type)
    )
    connection.commit()
    print("Debt added successfully!")

def view_debts(user_id):
    cursor.execute(
        "SELECT id, person_name, amount, type FROM debts WHERE user_id = ?",
        (user_id,)
    )
    debts = cursor.fetchall()
    if not debts:
        print("No debts found!")
        return

    print("Your debts:")
    for debt in debts:
        print(f"ID: {debt[0]}, Person: {debt[1]}, Amount: {debt[2]}, Type: {debt[3]}")

def reduce_debt(user_id, debt_id, paid_amount):
    cursor.execute(
        "SELECT amount FROM debts WHERE id = ? AND user_id = ?",
        (debt_id, user_id)
    )
    debt = cursor.fetchone()

    if not debt:
        print(" Debt not found!\n ")
        return

    current_amount = debt[0]

    if paid_amount <= 0:
        print(" Paid amount must be positive!\n ")
        return

    if paid_amount > current_amount:
        print(" Paid amount is greater than debt!\n ")
        return

    new_amount = current_amount - paid_amount

    if new_amount == 0:
        cursor.execute(
            "DELETE FROM debts WHERE id = ? AND user_id = ?",
            (debt_id, user_id)
        )
        connection.commit()
        print(" Debt fully paid and removed!\n ")
    else:
        cursor.execute(
            "UPDATE debts SET amount = ? WHERE id = ? AND user_id = ?",
            (new_amount, debt_id, user_id)
        )
        connection.commit()
        print(f" Debt updated. Remaining amount: {new_amount}\n ")
