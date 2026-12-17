import hashlib
import hmac
import sqlite3
from Backend.database import get_connection


def verify_password(password, stored_hash):

    salt, password_hash = stored_hash.split(":")

    salt = bytes.fromhex(salt)

    new_hash = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 200000)

    return hmac.compare_digest(new_hash.hex(), password_hash)


def login_user(username, password):

    con = get_connection()

    user = con.execute(
        "SELECT user_id, username, password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()

    con.close()

    if user is None:
        return None

    if verify_password(password, user[2]):
        return user

    return None


current_user = None


def set_current_user(user):
    global current_user
    current_user = user


def get_current_user():
    return current_user


def logout_user():
    global current_user
    current_user = None
