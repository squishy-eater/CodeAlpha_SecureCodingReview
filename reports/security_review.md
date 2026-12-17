# Secure Coding Review – AAROH

**Internship:** CodeAlpha Cybersecurity Internship  
**Task:** Task 3 – Secure Coding Review  
**Application:** AAROH – Disaster Relief Coordination and Family Check-in Application  
**Language:** Python  
**Framework:** FastAPI  
**Database:** SQLite  
**Static Analysis Tool:** Bandit 1.9.4  
**Assessment Type:** Static analysis and manual code review

---

## 1. Executive Summary

A security review was conducted on the Python backend of the AAROH application. The assessment used Bandit for static analysis and manual source-code inspection to identify potential security weaknesses and coding issues.

Bandit scanned 234 lines of code and reported no issues.

However, manual inspection identified areas requiring improvement, including missing authentication and authorization, insufficient input validation, and potential information disclosure.

Recommendations are provided to improve the application's security, reliability, and data protection.

## 2. Project Overview

AAROH is a disaster relief coordination application designed to manage disaster reports, relief requests, and their status updates.

The backend is developed using FastAPI and uses SQLite for database storage.

The application provides API endpoints for submitting reports, managing relief requests, and viewing dashboard information.

## 3. Scope of Assessment

The assessment covered:

- Python backend source code.
- API endpoint implementation.
- Input validation.
- Database operations.
- Authentication and authorization controls.
- Error and resource handling.
- Static analysis using Bandit.

The review was limited to the supplied backend source. No live penetration testing or external system testing was performed. The frontend was not included in this assessment.

## 4. Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend framework |
| SQLite | Database |
| Bandit 1.9.4 | Static security analysis |
| Manual inspection | Source code review |
| Visual Studio Code / Antigravity | Code inspection and development |

## 5. Methodology

The assessment followed these steps:

1. Identified the application and selected the Python backend for review.
2. Inspected the source code manually.
3. Ran Bandit to identify common Python security issues.
4. Examined API endpoints and database operations.
5. Classified findings according to their potential impact.
6. Prepared recommendations and secure coding improvements.

## 6. Static Analysis Results

Bandit was executed against the source directory.

**Scan summary:**

| Metric | Result |
|---|---:|
| Tool version | 1.9.4 |
| Python version | 3.15.0 |
| Lines of code scanned | 234 |
| High severity issues | 0 |
| Medium severity issues | 0 |
| Low severity issues | 0 |
| Total issues identified | 0 |

**Result:** No issues identified by Bandit.

This result indicates that the scanner did not detect any of the security patterns covered by its enabled checks. It does not establish that the application is free from vulnerabilities.

## 7. Manual Code Review Findings

### Finding 1: Missing Authentication and Authorization

**Severity:** Medium – potentially High if publicly accessible.

**Description:** The API endpoints do not implement authentication or authorization checks.

**Evidence:** The report, relief-request, and status-update endpoints do not verify the identity or permissions of the requesting user.

**Potential Impact:** If the API is accessible to unauthorized users, they may be able to view records or modify application data.

**Recommendation:**
- Implement authentication for protected endpoints.
- Introduce role-based authorization.
- Restrict status updates to authorized users.
- Protect administrative operations.

### Finding 2: Insufficient Input Validation

**Severity:** Medium.

**Description:** The Pydantic models define basic data types but do not enforce meaningful constraints on several user-provided fields.

**Evidence:** Fields such as `quantity`, `urgency`, `description`, and `location` lack suitable range, length, or allowed-value restrictions.

**Potential Impact:** Invalid or unexpected input may affect application functionality and data quality.

**Recommendation:**
- Use Pydantic field constraints.
- Require positive quantities.
- Restrict urgency to predefined values.
- Apply suitable maximum lengths to text fields.
- Validate all incoming data before database operations.

### Finding 3: Potential Information Disclosure

**Severity:** Medium – dependent on endpoint exposure and data sensitivity.

**Description:** The GET endpoints return complete database records.

**Evidence:** The `/reports` and `/relief-requests` endpoints retrieve all columns using `SELECT *` and return the records.

**Potential Impact:** If records contain sensitive information and the endpoints are accessible without authorization, information may be disclosed to unintended users.

**Recommendation:**
- Require authorization for sensitive endpoints.
- Return only necessary fields.
- Apply pagination and appropriate filtering.
- Avoid exposing personal or sensitive information unnecessarily.

### Finding 4: Database Initialization Inconsistency

**Severity:** Low – functional reliability issue, not a confirmed security vulnerability.

**Description:** The database initialization function creates the `relief_requests` table, but the report endpoints use a `disaster_reports` table.

**Evidence:** The initialization code does not create the `disaster_reports` table, although the report endpoints query and insert into it.

**Potential Impact:** On a fresh database, report-related operations may fail because the required table does not exist.

**Recommendation:**
- Create the `disaster_reports` table during database initialization.
- Use a consistent database schema.
- Test database initialization and API operations using a fresh database.

### Finding 5: Database Connection Resource Management

**Severity:** Low.

**Description:** Database connections are manually closed after operations.

**Evidence:** The code uses `sqlite3.connect()` and explicitly calls `connection.close()` after database operations without a guaranteed cleanup mechanism for exceptions.

**Potential Impact:** If an exception occurs before the connection is closed, database resources may remain open longer than necessary.

**Recommendation:**
- Use context managers for database connection management.
- Ensure resources are released even when exceptions occur.
- Implement consistent exception handling.

## 8. Positive Security Observations

The review also identified positive practices:

- SQL queries use parameterized placeholders (`?`) for supplied values.
- UUIDs are used to generate report and request identifiers.
- UTC timestamps are used for record creation.
- Status updates check values against predefined allowed-status lists.
- Bandit did not identify any issues in the scanned source.

Parameterized SQL queries help reduce SQL injection risks in the reviewed database operations.

## 9. Secure Coding Recommendations

The following practices are recommended:

1. Implement authentication and authorization for protected API operations.
2. Validate and restrict all user-supplied data.
3. Avoid returning unnecessary database fields.
4. Use parameterized SQL queries consistently.
5. Handle database connections using context managers.
6. Implement structured exception handling.
7. Keep database schemas consistent and test initialization.
8. Use secure configuration practices when deploying the application.
9. Maintain appropriate logging and monitoring.
10. Perform regular security reviews as the application develops.

## 10. Limitations of the Assessment

- The assessment focused on the supplied Python backend.
- The frontend was not included in the review.
- No live penetration testing was performed.
- No external systems were tested.
- Bandit detects only certain classes of Python security issues.
- Deployment configuration and actual network exposure were not assessed.

Therefore, the findings represent a code-level review and should not be treated as a complete security certification.

## 11. Conclusion

The Secure Coding Review of the AAROH backend was completed using Bandit static analysis and manual source-code inspection.

Bandit reported no issues across the 234 scanned lines. Manual inspection nevertheless identified areas requiring improvement, particularly authentication, authorization, input validation, and information access controls.

The review also identified a database initialization inconsistency and opportunities to improve resource management.

Implementing the recommendations in this report would help improve the security, reliability, and maintainability of the AAROH application.

**Assessment status:** Code-level review completed. Recommended improvements have been documented; they have not been implemented or independently verified.