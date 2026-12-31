# 🐍 Python Project 1: Personal Data Collector
 
A simple, beginner-friendly Python program that collects a few personal details and shows each value along with its data type and memory ID.
 
**Author:** Uday Jitendra Patil
 
---
 
## 📌 Overview
 
This project is made to practise basic Python concepts:
 
- Taking input from the user
- Displaying output on the screen
- Storing values in variables
- Converting between data types
- Checking data types and memory IDs
 
## 📝 What It Collects
 
| Detail           | Data type | Conversion used                  |
|------------------|-----------|----------------------------------|
| Full name        | `str`     | None (`input()` returns a `str`) |
| Age              | `int`     | `int()`                          |
| Height in metres | `float`   | `float()`                        |
| Favourite number | `int`     | `int()`                          |
 
## ⚙️ How It Works
 
1. **Input:** The program asks for your details using `input()`, which always reads text (`str`).
2. **Conversion:** `int()` turns age and favourite number into whole numbers, and `float()` turns height into a decimal number.
3. **Output:** `print()` with f-strings displays the information clearly.
4. **Inspection:** Two built-in functions describe each value:
   - `type()` shows its data type, such as `str`, `int` or `float`.
   - `id()` shows the object's unique identity number. In CPython, the standard version of Python, this is its memory address.
 
## 🚀 How to Run
 
1. Install [Python 3](https://www.python.org/downloads/).
2. Download or clone this repository.
3. Open a terminal in the project folder and run:
 
```bash
python project_1.py
```
 
On macOS or Linux, you may need to use `python3` instead.
 
## 💡 Sample Output
 
This is an illustration. The exact prompts depend on the script, and the ID numbers will differ on your computer.
 
```text
Enter your full name: Alex Sharma
Enter your age: 20
Enter your height in metres: 1.75
Enter your favourite number: 7
 
Name: Alex Sharma | Type: <class 'str'> | ID: 140234866534896
Age: 20 | Type: <class 'int'> | ID: 140234867112464
Height: 1.75 | Type: <class 'float'> | ID: 140234866321456
Favourite number: 7 | Type: <class 'int'> | ID: 140234867112048
```
 
## 📚 What I Learned
 
This small project is a great way to understand variables, data types, type conversion and user interaction in Python.
 
