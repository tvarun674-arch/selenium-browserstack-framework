# Selenium BrowserStack Framework

Portfolio test automation for [SauceDemo](https://www.saucedemo.com/), using Python, Selenium, PyTest and Page Object Model.

## Local execution
```bash
python -m pip install -r requirements.txt
pytest -q --html=reports/report.html --self-contained-html
```
Requires a locally available Chrome browser and compatible ChromeDriver (Selenium Manager can acquire a driver where network access permits).

## BrowserStack execution
1. Install dependencies: `python -m pip install -r requirements.txt`
2. Export `BROWSERSTACK_USERNAME` and `BROWSERSTACK_ACCESS_KEY` privately (never commit them).
3. Run `browserstack-sdk setup --framework pytest --username "$BROWSERSTACK_USERNAME" --key "$BROWSERSTACK_ACCESS_KEY"`.
4. Review `browserstack.yml`.
5. Run `browserstack-sdk pytest -q test_login.py`.

The public SauceDemo URL does not require BrowserStack Local; set `browserstackLocal: true` only if testing a local/private app.

## CI
GitHub Actions uses repository secrets `BROWSERSTACK_USERNAME` and `BROWSERSTACK_ACCESS_KEY`. No account credentials are included in this repository.

## Validation
These are automated test implementations; real BrowserStack runs and CI results are **not yet verified**. Do not claim a passing cloud run until a real run provides a report.
