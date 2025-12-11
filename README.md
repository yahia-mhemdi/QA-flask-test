# Flask Demo Project

A minimal Flask application with endpoints and comprehensive testing examples.

## Project Structure

```
flask-demo/
├── app.py                      # Flask application
├── requirements.txt            # Python dependencies
├── templates/
│   └── index.html             # HTML page with button
├── tests/
│   ├── test_app.py            # Pytest unit tests
│   ├── test_selenium.py       # Selenium browser test
│   └── test_playwright.py     # Playwright browser test
├── postman_hello_test.json    # Postman API test collection
├── jmeter_load_test.jmx       # JMeter load test script
└── OWASP_ZAP_INSTRUCTIONS.md  # Security scan instructions
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Flask App

```bash
python app.py
```

App runs on `http://localhost:5000`

## Endpoints

- **GET /** - Returns HTML page with button
- **GET /hello** - Returns `{"message": "Hello, World!"}`
- **GET /add?x=1&y=2** - Returns `{"x": 1, "y": 2, "result": 3}`

## Testing

### 1. Pytest (Unit Tests)

Tests the `add()` function with various scenarios:

```bash
pytest tests/test_app.py -v
```

### 2. Postman (API Test)

Import `postman_hello_test.json` in Postman and run the `/hello` test.

### 3. Selenium (Browser Test)

Verifies button text on the HTML page:

```bash
python tests/test_selenium.py
```

Requires: Chrome browser + ChromeDriver

### 4. Playwright (Browser Test)

Verifies page title:

```bash
python tests/test_playwright.py
```

Installs browsers automatically on first run.

### 5. JMeter (Load Test)

Load tests `/hello` endpoint with 10 requests:

```bash
jmeter -n -t jmeter_load_test.jmx -l jmeter_results.jtl -j jmeter.log
```

Results saved to `jmeter_results.jtl`

### 6. OWASP ZAP (Security Scan)

See `OWASP_ZAP_INSTRUCTIONS.md` for detailed instructions.

Quick scan:

```bash
docker run -t owasp/zap2docker-baseline:latest zap-baseline.py -t http://localhost:5000
```

## Test Summary

| Tool       | Test                        | File                        |
| ---------- | --------------------------- | --------------------------- |
| Pytest     | Unit test add() function    | `tests/test_app.py`         |
| Postman    | GET /hello API endpoint     | `postman_hello_test.json`   |
| Selenium   | Button text on page         | `tests/test_selenium.py`    |
| Playwright | Page title verification     | `tests/test_playwright.py`  |
| JMeter     | Load test (10 requests)     | `jmeter_load_test.jmx`      |
| OWASP ZAP  | Security vulnerability scan | `OWASP_ZAP_INSTRUCTIONS.md` |
