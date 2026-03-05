# XYZ Bank End-to-End Tests

## About

End-to-end test suite for the [XYZ Bank demo application](https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login)
using Playwright and pytest. The suite covers customer login/logout, deposits, withdrawals,
and Bank Manager operations across 6 test scenarios (12 parametrized test cases).

Tests run in **parallel by default** (`-n auto`) via pytest-xdist. `xdist_group` markers
keep tests that share a backend account on the same worker to prevent race conditions.

## Project Structure

```
nordhealth_homework/
├── config.py                              # URL and timeout constants
├── conftest.py                            # Browser lifecycle fixtures (banking_page, bank_manager_page)
├── pytest.ini                             # pytest defaults (Chromium, headed, -n auto)
├── pyproject.toml                         # Poetry dependencies and tool configuration
├── Makefile                               # Task runner shortcuts (test, lint, typecheck)
├── pages/
│   ├── locators/
│   │   └── banking_locators.py            # All selectors for the XYZ Bank application
│   └── page_objects/
│       └── banking_page.py                # Page Object: login, customer dashboard, bank manager
└── tests/
    └── test_banking.py                    # 6 test scenarios for the banking application
```

The project follows the **Page Object Pattern**: selectors live in `locators/`, page behaviour
in `page_objects/`, and test logic in `tests/`.

## Test Coverage

| # | Test | xdist group | Details |
|---|------|-------------|---------|
| 1 | Customer login shows welcome greeting | — | Parametrized for all 5 demo customers |
| 2 | Customer logout returns to home screen | — | Verifies both login buttons reappear |
| 3 | Deposit increases balance by exact amount | `hermoine` | Parametrized for amounts: 100, 500, 1000; restores balance after each case |
| 4 | Withdrawal exceeding balance shows failure message | — | Deposits 200, attempts to withdraw balance + 1; restores balance |
| 5 | Bank Manager: add customer shows confirmation alert | `bank_manager` | Submits the Add Customer form |
| 6 | Bank Manager: customer search filters results | `bank_manager` | Filters by name fragment |

Tests in the same `xdist_group` run sequentially on the same worker; all other tests run
fully in parallel.

## Fixtures

| Fixture | Scope | Description |
|---------|-------|-------------|
| `banking_page` | function | Fresh browser + `BankingPage` instance; browser is closed after each test |
| `bank_manager_page` | function | Extends `banking_page`: navigates and logs in as Bank Manager |

## Setup & Usage

[Poetry](https://python-poetry.org/) is used for dependency management. All `make` commands
run inside the Poetry venv automatically — no manual activation needed.

### One-time setup

```bash
pip install poetry                   # 1. Install Poetry
poetry install                       # 2. Install project dependencies
poetry run playwright install        # 3. Install Playwright browsers
pre-commit install                   # 4. Install pre-commit hooks (optional)
```

> To activate the venv manually (Poetry 2.0+): `poetry env activate`

### Running tests

```bash
make test          # run all tests (Chromium, headed, parallel)
make test-headed   # run with slow-motion for debugging
make test-ff       # run on Firefox
```

Or directly with pytest:

```bash
pytest                                        # Chromium, headed, -n auto (pytest.ini defaults)
pytest -n 0                                   # disable parallelism (serial, useful for debugging)
pytest --browser firefox                      # Firefox
pytest --browser chromium --browser firefox   # both browsers
pytest -k "deposit"                           # run only deposit tests
```

### Code quality

```bash
make lint          # run all pre-commit hooks (black, isort, flake8, mypy, pylint)
make typecheck     # run mypy only
```

### Artifacts

```bash
pytest --screenshot=only-on-failure  # capture screenshots on failure
pytest --video=retain-on-failure     # record video on failure
```

Results are saved to `test-results/` by default.
