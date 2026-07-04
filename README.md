# Web UI Test Automation Framework

A cross-browser end-to-end UI automation framework built with Python, Selenium WebDriver, WebDriverIO, and Pytest. The repo includes a small demo web app, reusable Page Object Model components, browser factory helpers, sample automated test suites, GitHub Actions CI, and a custom HTML report generator.

## What is included

- Static demo app in `app/` for repeatable local UI testing.
- Python Selenium framework with Page Object Model classes in `framework/`.
- Pytest suite in `tests/python/` with functional, boundary, and negative cases.
- WebDriverIO suite in `tests/wdio/` for JavaScript-based browser automation.
- Custom HTML report generator in `framework/reporting/html_report.py`.
- GitHub Actions workflow in `.github/workflows/ui-tests.yml`.

## Quick start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
```

The demo app is static. You can open `app/index.html` directly, or run a local server:

```powershell
python -m http.server 8080 -d app
```

Then browse to `http://localhost:8080`.

## Run Python UI tests

```powershell
$env:BROWSER="chrome"
$env:HEADLESS="true"
pytest
```

Supported browsers are `chrome`, `firefox`, and `edge`. Selenium Manager handles driver resolution when the matching browser is installed.

The Pytest run writes:

- `reports/results.json`
- `reports/report.html`

You can also generate a sample report manually:

```powershell
python -m framework.reporting.html_report reports/sample-results.json reports/report.html
```

## Run WebDriverIO tests

```powershell
npm install
npm test
```

To change the browser:

```powershell
$env:BROWSER="firefox"
npm test
```

## Push to GitHub

Create a new empty GitHub repository named `web-ui-test-automation-framework`, then run:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/web-ui-test-automation-framework.git
git branch -M main
git push -u origin main
```

Shortcut to create the repository in your browser:

[Create GitHub repo](https://github.com/new?name=web-ui-test-automation-framework&description=Cross-browser%20web%20UI%20test%20automation%20framework%20with%20Selenium%2C%20WebDriverIO%2C%20Pytest%2C%20POM%2C%20CI%2C%20and%20custom%20HTML%20reports)

