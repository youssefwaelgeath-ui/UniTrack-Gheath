import hashlib
import secrets


def hash_password(password):

    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, 200000
    )

    return salt.hex() + ":" + password_hash.hex()


from Backend.database import get_connection


def username_exists(username):
    con = get_connection()

    result = con.execute(
        "SELECT user_id FROM users WHERE username = ?", (username,)
    ).fetchone()

    con.close()

    return result is not None


def validate_signup(username, password, confirm):

    if username == "" or password == "" or confirm == "":  ## empty
        return False, "All fields are required"

    if password != confirm:  ## wrong password
        return False, "Passwords do not match"

    if len(password) < 3:
        return False, "Password must be at least 3 characters"

    return True, "Sign Up successful"


def register_user(username, password, confirm):

    valid, message = validate_signup(username, password, confirm)

    if not valid:
        return False, message

    if username_exists(username):
        return False, "Username already exists"

    password_hash = hash_password(password)

    con = get_connection()

    con.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, password_hash),
    )

    con.commit()
    con.close()

    return True, "Sign Up successful"
