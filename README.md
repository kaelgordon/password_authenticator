# 🔐 Password Strength Checker (Python)

A simple command-line Python tool that validates whether a password meets basic security requirements.

## 📌 Features

This program checks if a password contains:

* At least **8 characters**
* At least **one uppercase letter**
* At least **one lowercase letter**
* At least **one number**
* At least **one symbol** (e.g. `! @ # $ %`)

## 🛠️ How It Works

The program:

1. Takes user input for a password
2. Scans each character
3. Tracks required conditions using boolean flags
4. Returns `True` if all requirements are met, otherwise `False`

## ▶️ Usage

Run the script:

```bash
python password_checker.py
```

Then enter a password when prompted.

Example:

```
Enter your password: Test123!
Password is valid!
```

## 📚 What I Learned

* Looping through strings in Python
* Using string methods like:

  * `.isupper()`
  * `.islower()`
  * `.isdigit()`
  * `.isalnum()`
* Boolean logic and condition checking
* Structuring code using functions

## 🚀 Future Improvements

* Provide feedback on *which* requirements are missing
* Add password strength levels (Weak / Medium / Strong)
* Check against common passwords
* Convert into a GUI or web-based tool

---

Built as part of my Python learning journey.

