from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import json
import math
import os
import zipfile


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("PORT", 3000))

PROJECT_FILES = [
    "main.py",
    "index.html",
    "style.css",
    "script.js",
    "README.md",
]


def calculate_grade(marks):
    total = sum(marks)
    percentage = round((total / 500) * 100, 2)
    passed = all(mark >= 35 for mark in marks)

    if not passed:
        status = "FAIL"
        grade = "NG"
    else:
        status = "PASS"
        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B+"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 50:
            grade = "C+"
        elif percentage >= 40:
            grade = "C"
        else:
            grade = "D"

    if total == int(total):
        formatted_total = int(total)
    else:
        formatted_total = round(total, 2)

    return {
        "totalMarks": formatted_total,
        "maxMarks": 500,
        "percentage": percentage,
        "grade": grade,
        "status": status,
    }


def create_project_zip():
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
        for filename in PROJECT_FILES:
            file_path = os.path.join(BASE_DIR, filename)
            if os.path.isfile(file_path):
                zip_file.write(file_path, os.path.join("student-grade-calculator", filename))
    buffer.seek(0)
    return buffer.getvalue()


class GradeCalculatorHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_file(self, filename, content_type):
        file_path = os.path.join(BASE_DIR, filename)
        if not os.path.isfile(file_path):
            self.send_error(404, "File not found")
            return
        with open(file_path, "rb") as file:
            content = file.read()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self.send_file("index.html", "text/html; charset=utf-8")
        elif self.path == "/style.css":
            self.send_file("style.css", "text/css; charset=utf-8")
        elif self.path == "/script.js":
            self.send_file("script.js", "application/javascript; charset=utf-8")
        elif self.path == "/student-grade-calculator.zip":
            zip_bytes = create_project_zip()
            self.send_response(200)
            self.send_header("Content-Type", "application/zip")
            self.send_header(
                "Content-Disposition",
                'attachment; filename="student-grade-calculator.zip"',
            )
            self.send_header("Content-Length", str(len(zip_bytes)))
            self.end_headers()
            self.wfile.write(zip_bytes)
        else:
            self.send_error(404, "Not found")

    def do_POST(self):
        if self.path != "/calculate":
            self.send_error(404, "Not found")
            return

        content_length = int(self.headers.get("Content-Length", 0))
        if content_length <= 0:
            self.send_json(400, {"error": "Empty request body."})
            return

        try:
            raw_body = self.rfile.read(content_length)
            data = json.loads(raw_body.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            self.send_json(400, {"error": "Invalid JSON data."})
            return

        student_name = str(data.get("studentName", "")).strip()
        if not student_name:
            self.send_json(400, {"error": "Please enter the student name."})
            return

        subject_keys = [
            ("english", "English"),
            ("mathematics", "Mathematics"),
            ("physics", "Physics"),
            ("chemistry", "Chemistry"),
            ("computer", "Computer"),
        ]

        marks = []
        for key, label in subject_keys:
            raw_value = data.get(key)
            if raw_value is None or str(raw_value).strip() == "":
                self.send_json(400, {"error": f"Please enter marks for {label}."})
                return
            try:
                mark = float(raw_value)
            except (TypeError, ValueError):
                self.send_json(400, {"error": f"Marks for {label} must be a valid number."})
                return

            if math.isnan(mark) or math.isinf(mark) or mark < 0 or mark > 100:
                self.send_json(
                    400,
                    {"error": f"Marks for {label} must be between 0 and 100."},
                )
                return

            marks.append(mark)

        result = calculate_grade(marks)
        result["studentName"] = student_name
        self.send_json(200, result)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", PORT), GradeCalculatorHandler)
    print(f"Student Grade Calculator running at http://localhost:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
