```bash
#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Ensure required environment variables are set
if [[ -z "$SONAR_TOKEN" || -z "$SONAR_HOST_URL" || -z "$SONAR_PROJECT_KEY" ]]; then
  echo "Error: Required environment variables SONAR_TOKEN, SONAR_HOST_URL, or SONAR_PROJECT_KEY are not set."
  exit 1
fi

# Run tests and generate coverage report
echo "Running tests and generating coverage report..."
pytest --cov=. --cov-report=xml

# Run SonarQube scanner
echo "Running SonarQube scanner..."
sonar-scanner \
  -Dsonar.projectKey="${SONAR_PROJECT_KEY:-sample-fastapi-project}" \
  -Dsonar.host.url="${SONAR_HOST_URL:-http://localhost:9000}" \
  -Dsonar.login="$SONAR_TOKEN"
```

---

### Explanation:
1. **`sonar-project.properties`**:
   - `sonar.projectKey`, `sonar.host.url`, and `sonar.login` use environment variables with default values for flexibility and security.
   - `sonar.sources` is set to the current directory (`.`) to include all source files.
   - `sonar.tests` is also set to the current directory, and `sonar.test.inclusions` ensures only test files (e.g., `test_*.py`) are included as test files.
   - `sonar.python.coverage.reportPaths` is set to `coverage.xml`, which is the default output of `pytest-cov`.
   - Exclusions are added for `__pycache__` and Markdown files (`*.md`).
   - Python version is explicitly set to 3.11.

2. **`sonar-scan.sh`**:
   - The script ensures required environment variables (`SONAR_TOKEN`, `SONAR_HOST_URL`, `SONAR_PROJECT_KEY`) are set before proceeding.
   - It runs `pytest` with coverage enabled and generates a `coverage.xml` file.
   - Finally, it runs the `sonar-scanner` CLI with the appropriate parameters.

This setup ensures the repository is properly analyzed by SonarQube while adhering to best practices for security and flexibility.