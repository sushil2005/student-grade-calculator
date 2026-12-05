const gradeForm = document.getElementById("grade-form");
const studentNameInput = document.getElementById("student-name");
const englishInput = document.getElementById("english");
const mathematicsInput = document.getElementById("mathematics");
const physicsInput = document.getElementById("physics");
const chemistryInput = document.getElementById("chemistry");
const computerInput = document.getElementById("computer");
const calculateBtn = document.getElementById("calculate-btn");
const clearBtn = document.getElementById("clear-btn");
const errorMessage = document.getElementById("error-message");
const resultCard = document.getElementById("result-card");

const resultName = document.getElementById("result-name");
const resultTotal = document.getElementById("result-total");
const resultPercentage = document.getElementById("result-percentage");
const resultGrade = document.getElementById("result-grade");
const resultStatus = document.getElementById("result-status");

function showError(message) {
  errorMessage.textContent = message;
  errorMessage.classList.remove("hidden");
  resultCard.classList.add("hidden");
}

function clearError() {
  errorMessage.textContent = "";
  errorMessage.classList.add("hidden");
}

function validateInputs() {
  const studentName = studentNameInput.value.trim();
  if (!studentName) {
    showError("Please enter the student name.");
    studentNameInput.focus();
    return null;
  }

  const subjects = [
    { key: "english", label: "English", input: englishInput },
    { key: "mathematics", label: "Mathematics", input: mathematicsInput },
    { key: "physics", label: "Physics", input: physicsInput },
    { key: "chemistry", label: "Chemistry", input: chemistryInput },
    { key: "computer", label: "Computer", input: computerInput },
  ];

  const payload = { studentName: studentName };

  for (let i = 0; i < subjects.length; i++) {
    const subject = subjects[i];
    const rawValue = subject.input.value.trim();

    if (rawValue === "") {
      showError("Please enter marks for " + subject.label + ".");
      subject.input.focus();
      return null;
    }

    const mark = Number(rawValue);
    if (Number.isNaN(mark) || mark < 0 || mark > 100) {
      showError("Marks for " + subject.label + " must be between 0 and 100.");
      subject.input.focus();
      return null;
    }

    payload[subject.key] = mark;
  }

  return payload;
}

function displayResult(data) {
  resultName.textContent = data.studentName;
  resultTotal.textContent = data.totalMarks + " / " + data.maxMarks;
  resultPercentage.textContent = Number(data.percentage).toFixed(2) + "%";
  resultGrade.textContent = data.grade;
  resultStatus.textContent = data.status;

  resultStatus.classList.remove("status-pass", "status-fail");
  if (data.status === "PASS") {
    resultStatus.classList.add("status-pass");
  } else {
    resultStatus.classList.add("status-fail");
  }

  resultCard.classList.remove("hidden");
}

gradeForm.addEventListener("submit", async function (event) {
  event.preventDefault();
  clearError();

  const payload = validateInputs();
  if (!payload) {
    return;
  }

  calculateBtn.disabled = true;

  try {
    const response = await fetch("/calculate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(payload),
    });

    const data = await response.json();

    if (!response.ok) {
      showError(data.error || "Unable to calculate result.");
      return;
    }

    displayResult(data);
  } catch (error) {
    showError("Unable to connect to the server. Make sure main.py is running.");
  } finally {
    calculateBtn.disabled = false;
  }
});

clearBtn.addEventListener("click", function () {
  gradeForm.reset();
  clearError();
  resultCard.classList.add("hidden");
  studentNameInput.focus();
});
