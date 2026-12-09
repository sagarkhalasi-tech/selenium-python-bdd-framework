# selenium-python-bdd-framework

A full test automation framework with **Selenium 4 + Python + Behave (BDD)**.
It tests a small **demo shop website that lives in this repo**, so you do not need the internet or any outside site.

![CI](https://github.com/sagarkhalasi-tech/selenium-python-bdd-framework/actions/workflows/ci.yml/badge.svg)

## What you get

- **BDD with Behave**: tests are written in plain English (Gherkin `.feature` files).
- **Page Object Model**: one class per page, so tests stay clean.
- **Selenium 4 + Selenium Manager**: no need to download browser drivers by hand.
- **Local demo website** (Flask): login, product search, cart, checkout, registration form and a JSON API.
  It starts and stops **automatically** when tests run (locally and in CI).
- **Explicit waits only**: no `sleep`, no implicit waits.
- **Data-driven tests** with `Scenario Outline` and `Examples` tables.
- **Tags**: `@smoke`, `@regression`, `@e2e`, `@api`, `@validation`.
- **API tests** with `requests` (no browser needed), and a test that checks UI and API agree.
- **Reports**: HTML report and JUnit XML. Failed steps save a **screenshot**.
- **Config per environment** (`dev` and `ci`) and **logging** to console and `logs/`.
- **Chrome and Firefox**, and an optional **Selenium Grid** with `docker-compose`.
- **Quality checks**: `ruff` (lint + format) and `mypy` (type hints).

**Size of the suite:** 7 feature files, 60 scenarios (including the rows of the `Examples` tables).

## Diagram 1: Framework architecture

```mermaid
flowchart LR
    F["Feature files<br/>(Gherkin)"] --> S["Step definitions<br/>features/steps"]
    E["environment.py<br/>hooks"] --> D["Driver factory<br/>Chrome / Firefox / Grid"]
    E --> L["LiveServer<br/>starts demo site"]
    S --> P["Page objects<br/>framework/pages"]
    S --> A["API client<br/>requests"]
    P --> W["Wait helpers"]
    P --> D
    D --> B(("Browser"))
    B --> APP["Demo shop website<br/>Flask"]
    A --> APP
    L --> APP
    C["config/settings.toml<br/>+ TEST_* env vars"] --> E
```

## Diagram 2: BDD flow, from feature to app

```mermaid
sequenceDiagram
    participant Feature as Feature file
    participant Step as Step definition
    participant Page as Page object
    participant Browser as Selenium + Browser
    participant App as Demo website
    Feature->>Step: "When I search for mouse"
    Step->>Page: products.search("mouse")
    Page->>Browser: type text, click, explicit wait
    Browser->>App: HTTP request
    App-->>Browser: HTML page
    Browser-->>Page: elements
    Page-->>Step: product names
    Step-->>Feature: assert passes or fails
```

## Diagram 3: CI flow (GitHub Actions)

```mermaid
flowchart TD
    PR["Push or Pull Request"] --> LINT["lint job<br/>ruff, mypy, step dry-run"]
    LINT --> T1["Chrome<br/>full suite"]
    LINT --> T2["Firefox<br/>@smoke"]
    LINT --> T3["Selenium Grid<br/>docker compose"]
    T1 --> ART["Artifacts<br/>HTML report, JUnit,<br/>screenshots, logs"]
    T2 --> ART
    T3 --> ART
```

## Quickstart

You need Python 3.11+ and Google Chrome (Firefox is optional).

```bash
git clone https://github.com/sagarkhalasi-tech/selenium-python-bdd-framework.git
cd selenium-python-bdd-framework
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt

# Run everything (the demo website starts by itself)
behave

# Run only smoke tests, with no browser window
TEST_HEADLESS=true behave --tags=@smoke

# Run one feature, or one tag
behave features/login.feature
behave --tags=@api
behave --tags="@regression and not @api"

# Use Firefox
behave -D browser=firefox

# Make an HTML report
mkdir -p reports && behave -f html -o reports/behave-report.html -f progress
```

You can also try the website yourself:

```bash
python -m flask --app demo_app.app run     # open http://127.0.0.1:5000  (user: standard_user / secret123)
```

### Selenium Grid (optional, needs Docker)

```bash
docker compose up --build --abort-on-container-exit --exit-code-from tests
```

This starts a Selenium hub, a Chrome node, and a container that runs the tests.

## Settings

Values come from `config/settings.toml`. Later items win:
**file < environment variable (`TEST_*`) < `behave -D`**.

| Setting | Env variable | `-D` option | Default (dev / ci) |
|---|---|---|---|
| environment | `TEST_ENV` | `-D env=ci` | `dev` |
| browser | `TEST_BROWSER` | `-D browser=firefox` | `chrome` |
| headless | `TEST_HEADLESS` | `-D headless=true` | `false` / `true` |
| timeout (seconds) | `TEST_TIMEOUT` | `-D timeout=20` | `10` / `15` |
| base URL | `TEST_BASE_URL` | `-D base_url=...` | empty = start local site |
| Selenium Grid URL | `TEST_GRID_URL` | `-D grid_url=...` | empty = local browser |

## Folder structure

```text
.
├── demo_app/               # the demo shop website (Flask) = system under test
│   ├── app.py              # pages and JSON API
│   ├── data.py             # products and users
│   └── templates/          # HTML pages (with data-test attributes)
├── framework/
│   ├── config.py           # settings (file + env + -D)
│   ├── driver_factory.py   # Chrome, Firefox, Selenium Grid
│   ├── waits.py            # explicit wait helpers
│   ├── server.py           # starts/stops the demo website
│   ├── logger.py           # logging setup
│   ├── parse_types.py      # custom step parameter types
│   ├── api/client.py       # requests client for the JSON API
│   └── pages/              # page objects (Page Object Model)
├── features/
│   ├── environment.py      # hooks: server, browser, screenshots
│   ├── *.feature           # Gherkin scenarios
│   └── steps/              # step definitions
├── config/settings.toml    # dev and ci settings
├── scripts/check_app.py    # quick check of the demo site (no browser)
├── .github/workflows/ci.yml
├── Dockerfile, docker-compose.yml   # Selenium Grid run
├── behave.ini, pyproject.toml, Makefile
└── requirements*.txt
```

## Feature files

| File | What it covers | Style |
|---|---|---|
| `login.feature` | login, logout, wrong details, locked user | Scenario Outline |
| `products.feature` | search, category filter, no results, price | Scenario Outline |
| `cart.feature` | add, remove, total of many items | Scenario Outline |
| `checkout.feature` | full purchase, form errors | Scenario Outline, `@e2e` |
| `register.feature` | form validation, all error messages | Scenario Outline + data table |
| `api.feature` | health, products, login, orders | `@api`, no browser |
| `ui_api_consistency.feature` | page price equals API price | UI + API |

## How to add a new test

1. Write the scenario in a `.feature` file.
2. Run `behave --dry-run`. Behave prints a step snippet for each missing step.
3. Add the step in `features/steps/` and put the browser actions in a page object.
4. Run `make lint` before you push.

## Good to know

- Locators use `data-test` attributes, so tests do not break when the design changes.
- Scenarios tagged `@api` do not open a browser, so they run fast.
- Tag a scenario `@wip` to skip it.
