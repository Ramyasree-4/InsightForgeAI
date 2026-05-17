import hashlib
import sqlite3
from utils.database import get_connection

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        hashed_pw = hash_password(password)
        cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, hashed_pw))
        conn.commit()
        return True, "User created successfully."
    except sqlite3.IntegrityError:
        return False, "Username already exists."
    except Exception as e:
        return False, str(e)
    finally:
        conn.close()

def verify_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        hashed_pw = hash_password(password)
        cursor.execute("SELECT id, username FROM users WHERE username = ? AND password_hash = ?", (username, hashed_pw))
        user = cursor.fetchone()
        if user:
            return True, user
        else:
            return False, "Invalid username or password."
    except Exception as e:
        return False, str(e)
    finally:
        conn.close()
