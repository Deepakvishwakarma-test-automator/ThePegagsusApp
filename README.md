# Selenium UI Automation Framework

Python UI automation starter using:

- Selenium
- Pytest
- Page Object Model (POM)

This starter is now mapped to the Pegasus auth signup flow at `https://web-qa-wkyg.onrender.com/signup`. The included page object and tests cover the real controls visible in the signup UI you shared.

## Project Structure

```text
.
|-- config/
|   `-- settings.py
|-- core/
|   |-- base_page.py
|   |-- driver_factory.py
|   `-- waits.py
|-- pages/
|   `-- signup_page.py
|-- tests/
|   |-- test_auth_navigation.py
|   `-- test_signup.py
|-- conftest.py
|-- pytest.ini
`-- requirements.txt
```

## Setup

1. Create a virtual environment.
2. Install dependencies:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Configuration

Environment variables:

- `APP_BASE_URL` default: `https://web-qa-wkyg.onrender.com/signup`
- `BROWSER` default: `chrome`
- `HEADLESS` default: `false`
- `IMPLICIT_WAIT` default: `5`

You can copy `.env.example` to `.env` and update the values for your application.

Example:

```powershell
$env:APP_BASE_URL="https://web-qa-wkyg.onrender.com/signup"
$env:BROWSER="chrome"
$env:HEADLESS="true"
pytest -m smoke
```

## Run Tests

```powershell
pytest
pytest -m smoke
pytest tests/test_signup.py
```

## Covered Scenarios

- Signup page loads with expected auth controls
- Create Account button is disabled on initial load
- Create Account button becomes enabled after valid required input and terms acceptance
- Password visibility toggle works
- Confirm password visibility toggle works
- Sign in button navigates away from signup

## Notes

- Selenium Manager will download/manage the browser driver automatically when supported by your environment.
- If the sign-in route differs from the current assumption, refine `test_auth_navigation.py` after capturing the login page URL or DOM.
- Once you share the login page HTML and actual success/error behavior, we can extend this into full end-to-end auth coverage.
- Reports are generated in `reports/report.html`.
