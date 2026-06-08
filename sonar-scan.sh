```bash
#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Ensure required environment variables are set
if [[ -z "$SONAR_TOKEN" ]]; then
  echo "Error: SONAR_TOKEN is not set."
  exit 1
fi

if [[ -z "$SONAR_HOST_URL" ]]; then
  echo "Error: SONAR_HOST_URL is not set."
  exit 1
fi

if [[ -z "$SONAR_PROJECT_KEY" ]]; then
  echo "Warning: SONAR_PROJECT_KEY is not set. Using default: sample-fastapi-project"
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
   - The `sonar.projectKey`, `sonar.host.url`, and `sonar.login` use environment variable placeholders with default values where applicable.
   - The `sonar.sources` and `sonar.tests` are set to the root directory (`.`) since the Python files and tests are in the root.
   - Test files are identified using the pattern `**/test_*.py`.
   - Coverage reports are expected to be generated in `coverage.xml` (via `pytest --cov`).
   - Exclusions include `__pycache__` and Markdown files (`*.md`).

2. **`sonar-scan.sh`**:
   - The script ensures that required environment variables (`SONAR_TOKEN`, `SONAR_HOST_URL`, `SONAR_PROJECT_KEY`) are set, with warnings or errors if they are missing.
   - It runs `pytest` with coverage enabled and generates a `coverage.xml` file.
   - Finally, it invokes the `sonar-scanner` CLI with the appropriate parameters.

This setup is tailored for a Python project using pytest for testing and coverage generation, and it adheres to the rules provided.