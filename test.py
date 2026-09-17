# vulnerable_test_app.py
# INTENTIONALLY VULNERABLE — FOR SECURITY SCANNER TESTING ONLY

import os
import requests

# 1. Hardcoded API tokens / secrets
GITHUB_TOKEN = "ghp_1234567890abcdefghijklmnopqrstuvwxyz"
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

API_KEY = "sk_test_51N3v3rG0nnaB3R3al"
JWT_SECRET = "super-secret-jwt-key-12345"

# 2. Hardcoded credentials
DATABASE_USER = "admin"
DATABASE_PASSWORD = "Admin@123456"
DB_CONNECTION = "mysql://admin:Admin@123456@localhost:3306/testdb"

# 3. Hardcoded sensitive configuration
ENCRYPTION_KEY = "0123456789abcdef0123456789abcdef"
DEBUG = True
ADMIN_EMAIL = "admin@example.com"

# 4. Insecure HTTP endpoint
API_URL = "http://example.com/api/v1/users"

# 5. Command injection vulnerability
def execute_command(user_input):
    command = "ping -c 1 " + user_input
    os.system(command)


# 6. SQL injection vulnerability
def get_user(username):
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    return query


# 7. Weak password hashing
import hashlib

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


# 8. Disabled TLS verification
def get_data():
    return requests.get(
        API_URL,
        headers={"Authorization": "Bearer " + API_KEY},
        verify=False
    )


# 9. Hardcoded authorization token
def admin_request():
    headers = {
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.fake.fake"
    }

    return requests.get(
        "https://example.com/admin",
        headers=headers
    )


# 10. Exception exposing sensitive information
def login(username, password):
    try:
        if username == DATABASE_USER and password == DATABASE_PASSWORD:
            return "Login successful"
        return "Invalid credentials"
    except Exception as e:
        print("Database password:", DATABASE_PASSWORD)
        print("Error:", e)


# 11. Insecure random number generation
import random

def generate_reset_token():
    return str(random.randint(100000, 999999))


# 12. Hardcoded internal IP
INTERNAL_SERVER = "192.168.1.100"
INTERNAL_PORT = 8080


if __name__ == "__main__":
    print("Test application started")
    print("DEBUG =", DEBUG)
