#  Password Strength Checker

A Python-based Password Strength Checker that evaluates password security using length, character diversity, entropy calculation, and common password detection. It also generates three stronger password suggestions when the entered password is weak.

##  Features

- **Password Strength Analysis:** Classifies passwords as Weak, Moderate, Strong, or Very Strong.
- **Password Scoring:** Provides a score out of 100.
- **Entropy Calculation:** Estimates password complexity.
- **Common Password Detection:** Identifies commonly used weak passwords.
- **Character Analysis:** Checks lowercase letters, uppercase letters, numbers, and special characters.
- **Stronger Password Suggestions:** Generates three alternative password suggestions for weak passwords.

##  Technologies Used

- Python 3
- `math` – Entropy calculation
- `string` – Character checking
- `random` – Password suggestion generation

##  Project Structure

```text
PASSWORD-STRENGTH-CHECKER/
│
├── password_checker.py
└── README.md
```

##  How to Run

**1. Clone the repository**

```bash
git clone https://github.com/DhruShetty2006/PASSWORD-STRENGTH-CHECKER.git
```

**2. Open the project folder**

```bash
cd PASSWORD-STRENGTH-CHECKER
```

**3. Run the Python program**

```bash
py password_checker.py
```

**4. Enter a password**

The program will analyze the password and display its strength, score, and entropy. If the password is weak, it will generate three alternative suggestions.

##  Password Strength Levels

| Score | Strength |
|---|---|
| Below 40 | Weak |
| 40–59 | Moderate |
| 60–79 | Strong |
| 80–100 | Very Strong |

##  Project Objective

The main objective of this project is to help users understand password security and encourage the use of stronger passwords by providing instant feedback and alternative suggestions.

##  Future Improvements

- Add a graphical user interface (GUI).
- Improve password suggestions using cryptographically secure randomness.
- Add checks against larger compromised-password databases.
- Improve password strength evaluation.

##  Author

**Dhru Shetty**

GitHub: [@DhruShetty2006](https://github.com/DhruShetty2006)

##  Disclaimer

This project is developed for educational purposes. Password strength scores are estimates and do not guarantee protection against password attacks. Avoid entering real or reused passwords into demonstration tools.
