import time

USERNAME = "admin"
PASSWORD = "Admin@123"

MAX_ATTEMPTS = 3
LOCK_TIME = 10

attempts = 0

while True:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == USERNAME and password == PASSWORD:
        print("Login successful! Welcome.")
        break
    else:
        attempts += 1
        print("Incorrect username or password.")

        remaining = MAX_ATTEMPTS - attempts
        if remaining > 0:
            print(f"Attempts remaining: {remaining}")

        if attempts == MAX_ATTEMPTS:
            print(f"Too many failed attempts. Access locked for {LOCK_TIME} seconds.")
            time.sleep(LOCK_TIME)
            attempts = 0
            print("You can try again now.\n")