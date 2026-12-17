# CodeAlpha – Secure Coding Review

**Internship:** CodeAlpha Cybersecurity Internship  
**Task:** Task 3 – Secure Coding Review

## Project Overview

This project performs a secure coding review of the Python backend of AAROH, a disaster relief coordination application developed using FastAPI and SQLite.

The objective is to identify potential security weaknesses, review coding practices, and recommend improvements.

## Objectives

- Identify potential security vulnerabilities.
- Perform static code analysis.
- Conduct manual source code inspection.
- Document security findings.
- Recommend secure coding practices.

## Technologies Used

- Python 3.15.0
- FastAPI
- SQLite
- Bandit 1.9.4
- Antigravity IDE

## Project Structure

```text
CodeAlpha_SecureCodingReview/
│
├── src/
│   └── aaroh_main_original.py
│
├── reports/
│   ├── security_review.md
│   ├── bandit_report.txt
│   └── bandit_report.json
│
├── screenshot/
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Clone the repository:

```powershell
git clone https://github.com/YOUR_USERNAME/CodeAlpha_SecureCodingReview.git
cd CodeAlpha_SecureCodingReview
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Running the Security Scan

Run Bandit against the source code:

```powershell
python -m bandit -r src -f txt -o reports/bandit_report.txt
```

Generate a JSON report:

```powershell
python -m bandit -r src -f json -o reports/bandit_report.json
```

## Results

Bandit scanned 234 lines of Python code and identified no issues.

Manual code review identified areas for improvement, including authentication, authorization, input validation, and database resource management.

Detailed findings and recommendations are available in:

`reports/security_review.md`

## Deliverables

- Original AAROH backend source copy.
- Bandit static analysis reports.
- Manual security review.
- Remediation recommendations.
- Project documentation.

## Limitations

This assessment is limited to source-code inspection and static analysis. It does not constitute a complete penetration test or security certification.

## Disclaimer

This project was performed for educational and defensive cybersecurity purposes as part of the CodeAlpha Cybersecurity Internship.
