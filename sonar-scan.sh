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
   - The `sonar.projectKey`, `sonar.host.url`, and `sonar.login` are configured to use environment variables with default values where applicable.
   - The `sonar.sources` and `sonar.tests` are set to the current directory (`.`) since the Python files and tests are in the root directory.
   - Exclusions are added for `__pycache__` and `.pyc` files.
   - The `sonar.python.coverage.reportPaths` is set to `coverage.xml`, which is the default output file for `pytest-cov`.

2. **`sonar-scan.sh`**:
   - The script ensures that the required environment variables (`SONAR_TOKEN`, `SONAR_HOST_URL`, and optionally `SONAR_PROJECT_KEY`) are set before proceeding.
   - It runs `pytest` with the `--cov` flag to generate a coverage report in `coverage.xml`.
   - Finally, it runs the `sonar-scanner` CLI with the appropriate parameters.

This setup should work seamlessly for the detected Python project.