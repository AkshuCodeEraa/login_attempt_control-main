# Login Attempt Control System

## Description
This is a Python-based Login Attempt Control System that restricts repeated incorrect login attempts to improve system security.

The system temporarily blocks access after a fixed number of failed password attempts, demonstrating basic protection against unauthorized access and brute-force attacks.

---

## Features
- User login authentication
- Limits incorrect password attempts
- Temporary access lock after multiple failures
- Displays remaining attempts
- Beginner-friendly Python project

---

## Technologies Used
- Python
- time module

---

## How It Works
The program checks the entered username and password against predefined credentials.

If the user enters incorrect credentials multiple times:
- The system counts failed attempts
- Access is temporarily locked
- User must wait before trying again

This demonstrates a simple brute-force attack prevention mechanism.

---

## How to Run

1. Install Python
2. Open terminal in project folder
3. Run the command:

```bash
python login_attempt_control.py
```

---

## Default Login Credentials

```text
Username: admin
Password: Admin@123
```

---

## Example

### Successful Login
```text
Enter username: admin
Enter password: Admin@123

Login successful! Welcome.
```

### Failed Attempts
```text
Incorrect username or password.
Attempts remaining: 2
```

### Access Lock
```text
Too many failed attempts. Access locked for 10 seconds.
```

---

## Project Structure

```text
Login-Attempt-Control-System/
│
├── login_attempt_control.py
└── README.md
```

---

## Real-World Applications
- ATM systems
- Banking applications
- Social media login systems
- Admin panels
- Cybersecurity authentication systems

---

## Author
Akash Singh