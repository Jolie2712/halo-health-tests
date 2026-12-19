# Halo Health – Automated UI Tests

End-to-end tests for [Halo Health](https://jolie2712.github.io/halo-health/), a crew health dashboard web app, written in **Python** with **Selenium** and **pytest**.

Each test describes real user behaviour: *"when a user does X, they see Y."*

## Results

| Tests | Passing | Bugs found |
|------:|--------:|-----------:|
| 10    | 8       | 2          |

The 2 failing tests are real bugs in the app, written up in [BUGS.md](BUGS.md).

## What is tested

- **Page basics**: page title, home page summary
- **Navigation**: menu links and the alert bell open the right pages
- **Alerts**: acknowledging an alert lowers the open-alert count
- **Blood pressure check-in**: normal and very high readings show the right message; saving updates progress
- **Settings**: low-light mode and CO₂ unit choices take effect

## How to run

Requires Python 3.10+ and Google Chrome.

```bash
git clone https://github.com/Jolie2712/halo-health-tests.git
cd halo-health-tests
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

## Project layout

- `conftest.py`: shared setup: opens and closes Chrome for each test, plus helpers to click buttons and wait for text
- `test_halo.py`: the 10 tests
- `BUGS.md`: bugs found by the tests