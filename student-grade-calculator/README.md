# Student Grade Calculator

A simple, beginner-friendly academic web application that calculates a student's total marks, percentage, letter grade, and pass/fail status across five subjects using a clean, responsive web interface and a built-in Python 3 HTTP server.

## Features

- Student name input and five subject mark inputs (English, Mathematics, Physics, Chemistry, Computer).
- Client-side and server-side validation ensuring marks are between `0` and `100`.
- Calculates:
  - Total marks out of `500`
  - Percentage
  - Grade (`A+`, `A`, `B+`, `B`, `C+`, `C`, `D`, or `NG`)
  - Result status (`PASS` only when every subject has at least `35` marks; otherwise `FAIL`)
- Clean white, minimal, responsive interface for desktop, tablet, and mobile devices.
- Clear button to reset inputs and results.

## Grading System

| Percentage | Grade |
| ---------- | ----- |
| 90–100     | A+    |
| 80–89      | A     |
| 70–79      | B+    |
| 60–69      | B     |
| 50–59      | C+    |
| 40–49      | C     |
| 35–39      | D     |
| Below 35   | NG    |

Note: A student passes only if every subject score is `35` or higher. If any subject is below `35`, the overall result is `FAIL` and the grade is `NG`.

## Technologies Used

- HTML5
- CSS3
- Vanilla JavaScript
- Python 3 (standard library `http.server`)

No external packages, frameworks, or databases are required.

## Project Structure

```text
student-grade-calculator/
├── main.py
├── index.html
├── style.css
├── script.js
└── README.md
```

## Installation and Setup

1. Ensure **Python 3** is installed on your computer.
2. Open the `student-grade-calculator` folder in VS Code or your terminal.

## How to Run

1. Open a terminal inside the `student-grade-calculator` directory.
2. Run the Python server:

```bash
python3 main.py
```

On Windows, you can also run:

```bash
python main.py
```

3. Open your web browser and visit:

```text
http://localhost:3000
```

## Example Result

Input:
- Student Name: `Aarav Sharma`
- English: `84`
- Mathematics: `92`
- Physics: `88`
- Chemistry: `79`
- Computer: `95`

Output:
- Student Name: `Aarav Sharma`
- Total Marks: `438 / 500`
- Percentage: `87.60%`
- Grade: `A`
- Result Status: `PASS`

## Author

Sushil Gaire
