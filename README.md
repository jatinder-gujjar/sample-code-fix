# FastAPI Sample Project with SonarQube Issues

This is a FastAPI project intentionally designed with various code quality issues for SonarQube analysis and demonstration purposes.

## ⚠️ WARNING
**This code contains intentional security vulnerabilities and code quality issues. DO NOT use in production!**

## Project Structure

```
sample-project/
├── main.py                      # FastAPI application with various issues
├── database.py                  # Database module with SQL injection vulnerabilities
├── auth.py                      # Authentication module with security issues
├── requirements.txt             # Python dependencies
├── sonar-project.properties     # SonarQube configuration
├── .gitignore                   # Git ignore file
└── README.md                    # This file
```

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload
```

The API will be available at: http://localhost:8000

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Intentional Issues Included

### Security Issues
1. **Hardcoded Credentials** - Database passwords and API keys in source code
2. **SQL Injection** - String concatenation in SQL queries
3. **Command Injection** - User input in system commands
4. **Weak Cryptography** - Using MD5 for password hashing
5. **No Input Validation** - Accepting user input without sanitization
6. **XSS Vulnerabilities** - Returning unsanitized user input in HTML
7. **Insecure Authentication** - Weak password requirements
8. **Token Issues** - No expiration time on JWT tokens
9. **Predictable Random** - Weak random number generation
10. **Information Disclosure** - Exposing sensitive configuration

### Code Smells
1. **Unused Variables** - Variables declared but never used
2. **Unused Imports** - Imported modules not being used
3. **Duplicated Code** - Same logic repeated multiple times
4. **Magic Numbers** - Hardcoded values without constants
5. **Cognitive Complexity** - Deeply nested if statements
6. **Too Many Parameters** - Functions with excessive parameters
7. **Broad Exception Catching** - Bare `except` clauses
8. **Dead Code** - Commented out code blocks
9. **Global Variables** - Using global state
10. **Empty Exception Handlers** - `pass` in except blocks

### Bugs
1. **No Zero Division Check** - Division without checking zero
2. **Missing Base Case** - Recursive function issues
3. **Resource Leaks** - Connections not properly closed
4. **Unnecessary Else** - `else` after return statements
5. **Timing Attacks** - Using `==` for sensitive string comparison

## Running SonarQube Analysis

### Prerequisites
- SonarQube server running (local or cloud)
- SonarScanner installed

### Running the Analysis

```bash
sonar-scanner
```

Or with Docker:
```bash
docker run --rm -v "$(pwd):/usr/src" sonarsource/sonar-scanner-cli
```

### SonarQube Configuration

The project includes a `sonar-project.properties` file with:
- Project key: `sample-fastapi-project`
- Project name: `FastAPI Sample Project with Issues`
- Source encoding: UTF-8
- Python version: 3.9

## Expected SonarQube Findings

When analyzed with SonarQube, this project should detect:
- 🔴 Multiple **Security Hotspots** (hardcoded credentials, weak cryptography)
- 🔴 Multiple **Vulnerabilities** (SQL injection, command injection, XSS)
- 🟡 Multiple **Code Smells** (complexity, duplication, dead code)
- 🟡 Multiple **Bugs** (potential runtime errors)
- 📊 Technical debt indicators

## Learning Objectives

This project demonstrates:
1. Common security vulnerabilities in web applications
2. Code quality issues detected by static analysis tools
3. Best practices violations in Python development
4. How SonarQube identifies and categorizes issues
5. The importance of code review and static analysis

## Fixing the Issues

To learn from this project:
1. Run SonarQube analysis
2. Review each issue reported
3. Understand why it's an issue
4. Practice fixing the issues following best practices
5. Re-run analysis to verify fixes

## License

This is a demonstration project for educational purposes only.
