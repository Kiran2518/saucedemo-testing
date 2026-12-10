# SauceDemo Testing

Manual and automated tests for the practice site https://www.saucedemo.com

## Contents
- `manual/test_cases.csv`: 30 test cases (login, sorting, cart, checkout, logout)
- `manual/defect_report.csv`: defect log
- `tests/test_smoke.py`: smoke tests with Python, PyTest and Playwright

## Run the automated tests
```
pip install -r requirements.txt
playwright install chromium
pytest -v --headed
```
