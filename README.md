# 🔐 Password Strength Checker

A Python command-line application that evaluates password strength based on multiple security criteria, generates cryptographically secure passwords, detects common passwords, provides security recommendations, and generates a detailed password analysis report.

---

![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🚀 Project Highlights

- 🔐 Secure password strength analysis
- 🎲 Cryptographically secure password generation
- ⚠️ Common password detection
- 📄 Automatic report generation
- 💻 Command-line interface (CLI)

## 📑 Table of Contents

- [Features](#-features)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Screenshots](#-screenshots)
- [How to Run](#-how-to-run)
- [Sample Report](#-sample-report)
- [Future Improvements](#-future-improvements)
- [What I Learned](#-what-i-learned)
- [License](#-license)

## ✨ Features

- 🔍 Analyze password strength
- 📏 Check password length
- 🔠 Detect uppercase and lowercase letters
- 🔢 Detect numbers
- 🔣 Detect special symbols
- ⚠️ Detect common passwords using a password list
- 💡 Provide password improvement suggestions
- 🔒 Secure password input using `getpass`
- 🎲 Generate cryptographically secure passwords using the `secrets` module
- 📄 Generate a password analysis report (`report.txt`)
- 🕒 Save the report with a timestamp

---

## 🛠️ Technologies Used

- Python 3.13
- `secrets`
- `string`
- `getpass`
- `datetime`

---

## 📂 Project Structure

```
password-strength-checker/
│
├── password_checker.py
├── common_passwords.txt
├── requirements.txt
├── LICENSE
├── .gitignore
├── README.md
│
└── screenshots/
    ├── menu.png
    ├── analysis.png
    ├── generator.png
    └── report.png
```

---

## 📸 Screenshots

### Main Menu

![Main Menu](screenshots/menu.png)

---

### Password Analysis

![Password Analysis](screenshots/analysis.png)

---

### Password Generator

![Password Generator](screenshots/generator.png)

---

### Generated Report

![Report](screenshots/report.png)

---

## 🚀 How to Run

### Clone the repository

```bash
git clone https://github.com/pratyushdas193/password-strength-checker.git
```

### Open the project

```bash
cd password-strength-checker
```

### Run the application

```bash
python password_checker.py
```
## 📦 Installation

No external Python packages are required.

Make sure Python 3.13 (or later) is installed on your system.

Verify your installation:

```bash
python --version
```

---

## 📋 Menu

```
1. Check Password
2. Generate Strong Password
3. Exit
```
## 🖥️ Example Output

```text
=============================================
PASSWORD SUMMARY
=============================================
Password Length    : 16
Uppercase Letters  : 4
Lowercase Letters  : 6
Numbers            : 5
Special Symbols    : 1
Total Score        : 8/8
---------------------------------------------
Password Strength  : 🟢 Strong
=============================================
```
---

## 📄 Sample Report

```
PASSWORD STRENGTH REPORT

Generated On       : 10-07-2026 09:57:51 PM

Password Length    : 16
Uppercase Letters  : 4
Lowercase Letters  : 6
Numbers            : 5
Special Symbols    : 1
Total Score        : 8/8
Password Strength  : Strong
Common Password    : No
```

---

## 💡 Future Improvements

- Graphical User Interface (GUI)
- Password entropy calculation
- Export reports as PDF
- Password history support
- Integration with a password breach database

---

## 📚 What I Learned

While building this project, I practiced:

- Python functions
- Conditional statements
- Loops
- File handling
- Exception handling
- String manipulation
- Password security concepts
- Cryptographically secure random generation
- Writing clean, modular code

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Pratyush Das**

MCA Student | Aspiring Cybersecurity Professional | Python Developer

If you found this project useful, consider giving it a ⭐ on GitHub.