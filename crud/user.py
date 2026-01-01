import hashlib
from core.db import cursor, connection

def register_user(email, password):
    if not email or not password:
        print(" Email and password are required! ")
        return

    hashed_password = hash_password(password)

    try:
        cursor.execute(
            "INSERT INTO users (email, password) VALUES (?, ?)",
            (email, hashed_password)
        )
        connection.commit()
        print(" Successfully registered! ")
    except:
        print(" Email already exists! ")


def login_user(email, password):
    if not email or not password:
        print(" Email va password are required!\n ")
        return None

    cursor.execute(
        "SELECT id, password FROM users WHERE email = ?",
        (email,)
    )
    user = cursor.fetchone()

    if not user:
        print(" User not found!\n ")
        return None

    user_id, saved_hash = user
    entered_hash = hash_password(password)

    if entered_hash == saved_hash:
        print(f" Successfully logged in. User ID: {user_id}\n ")
        return user_id
    else:
        print(" Incorrect password!\n ")
        return None

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()