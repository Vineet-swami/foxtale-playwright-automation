# Foxtale Playwright Automation

Python Playwright automation for `https://foxtale.in/` using a Page Object Model structure, Chrome execution, authentication session reuse, and an hourly runner.

## What this covers

- Homepage availability and hero CTA validation
- Header and footer navigation smoke coverage
- Collection to product detail to cart flow
- Guest authentication guard coverage
- Authenticated account access using saved session state
- Hourly execution script with timestamped reports

## Project structure

```text
Foxtale_automation/
├── .env.example
├── pytest.ini
├── requirements.txt
├── README.md
├── scripts/
│   ├── bootstrap_auth_state.py
│   └── run_hourly_suite.sh
├── src/foxtale_automation/
│   ├── config.py
│   ├── constants.py
│   ├── fixtures.py
│   ├── utils/
│   │   └── waits.py
│   └── pages/
│       ├── base_page.py
│       ├── home_page.py
│       ├── collection_page.py
│       ├── product_page.py
│       ├── cart_drawer.py
│       └── auth_page.py
├── tests/
│   ├── conftest.py
│   ├── test_authentication.py
│   └── test_storefront.py
└── ops/
    └── foxtale_hourly.cron
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chrome
cp .env.example .env
```

## Save authentication state

Foxtale appears to use a dynamic authentication flow. For hourly automation, the most reliable approach is to capture an authenticated browser session once and reuse it in scheduled runs.

```bash
source .venv/bin/activate
python scripts/bootstrap_auth_state.py
```

This opens Chrome in headed mode, waits for you to finish login manually, then saves the session to `auth/foxtale_user.json`.

## Run the suite

```bash
source .venv/bin/activate
pytest -m "smoke or auth"
```

## Run the hourly suite

```bash
source .venv/bin/activate
bash scripts/run_hourly_suite.sh
```

Results are written to `reports/` and `artifacts/`.

Each hourly run now also saves:

- `artifacts/<timestamp>/summary.txt` with pass/fail/skip counts and per-test results
- `artifacts/<timestamp>/screenshots/` with full-page screenshots for failed tests

## GitHub Actions

This project includes GitHub Actions for CI and scheduled runs:

- `.github/workflows/on-push-smoke.yml` runs smoke tests on push and pull requests
- `.github/workflows/hourly-playwright.yml` runs the hourly suite every hour and on manual trigger

The hourly GitHub workflow uploads:

- HTML report
- JUnit XML
- `summary.txt`
- failure screenshots

### Optional auth in GitHub Actions

If you want the authenticated account test to run in GitHub as well, store your Playwright login state as a repository secret:

```bash
base64 auth/foxtale_user.json
```

Create a GitHub repository secret named `FOXTALE_AUTH_STATE_B64` and paste the base64 output there. The workflow will restore `auth/foxtale_user.json` during the run.

If that secret is not set, the authenticated test will be skipped and the public/guest checks will still run.

### Important GitHub scheduling note

GitHub Actions cron is not guaranteed to start at the exact minute every hour. It is usually close, but there can be queue delay. For guaranteed machine-local hourly execution, keep the local cron entry installed too.

## Publish To GitHub

If this folder is not already its own git repository, run:

```bash
cd /Users/vineetswami/Documents/Foxtale_automation
git init
git add .
git commit -m "Add Foxtale Playwright automation suite"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```

## Cron setup

Install the sample cron entry if you want OS-level scheduling:

```bash
crontab ops/foxtale_hourly.cron
```

## Notes

- If the authentication flow needs OTP, keep the saved auth state refreshed when the session expires.
- If Foxtale adds captcha, bot protection, or login changes, we may need exact locators or a staging-safe auth strategy from you.
