# ShopLite — a practice project for SonarQube

ShopLite is a small shop-inventory web service written in Python (Flask).
It works, but it has been **deliberately written badly in about 30 places**:
security holes, real bugs, messy code, copy-paste, and missing tests.
Your job is to let SonarQube find them, then fix them and watch the score improve.

The answer sheet is in **ISSUES_CHEATSHEET.md** — try not to peek until after your first scan.

---

## What SonarQube words mean (plain English)

| Word in SonarQube | What it means |
|---|---|
| **Bug** (newer versions: *Reliability*) | Code that will do the wrong thing when it runs. |
| **Vulnerability** (newer: *Security*) | A hole an attacker could use. |
| **Security Hotspot** | Code that *might* be risky. A person must look and decide "safe" or "fix it". |
| **Code Smell** (newer: *Maintainability*) | Works, but is messy and hard to read or change. |
| **Coverage** | What % of the code is actually run by the tests. |
| **Duplications** | Code that was copy-pasted. |
| **Quality Gate** | A pass/fail check, e.g. "no new bugs and coverage of new code at least 80%". |
| **New Code** | Code changed since a starting point. SonarQube judges this most strictly. |

---

## What you need

- **Docker Desktop** (Windows/Mac) or Docker on Linux — this runs SonarQube.
- **Python 3.10 or newer** — this runs the app and its tests.
- About 4 GB of free memory for SonarQube.

---

## Step 1 — Start SonarQube

Open a terminal in this folder and run:

```bash
docker compose up -d sonarqube
```

Wait 1–2 minutes, then open **http://localhost:9000** in your browser.
Log in with **admin / admin**. It will ask you to choose a new password.

## Step 2 — Create a token (a key the scanner uses to log in)

1. Click your avatar (top right) → **My Account** → **Security**.
2. Under *Generate Tokens*: name it `shoplite`, type **Global Analysis Token**, click **Generate**.
3. Copy the token (it is shown only once).
4. In this folder, copy `.env.example` to a new file named `.env` and paste the token:

```
SONAR_TOKEN=squ_xxxxxxxxxxxxxxxxxxxxxxxx
```

## Step 3 — Run the tests (this makes the coverage report)

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest --cov=app --cov-report=xml --junitxml=test-results.xml
```

**Mac / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest --cov=app --cov-report=xml --junitxml=test-results.xml
```

You should see **8 passed** and a total coverage of about **50%**.
Two new files appear: `coverage.xml` and `test-results.xml`.

## Step 4 — Run the SonarQube scan

```bash
docker compose run --rm scanner
```

At the end you should see `EXECUTION SUCCESS`. Go back to **http://localhost:9000** —
the project **ShopLite Demo** is now there with its results.

> Every time you change code: repeat **Step 3** then **Step 4**.

---

## Practice exercises (tick as you go)

**Round 1 — Read the report**
- [ ] Open the project. Note the counts for Bugs/Reliability, Vulnerabilities/Security, Code Smells/Maintainability, Coverage %, Duplications %.
- [ ] Open **Issues**. Filter by type and by severity. Click one issue and read the "Why is this an issue?" tab.
- [ ] Open **Security Hotspots**. Review each one and mark it *Safe* or *To fix* (MD5, random token, debug mode, http URL, eval).
- [ ] Open **Code** → `app/reports.py`. See the duplicated block highlighted.
- [ ] Open **Code** → `app/security.py` and look at the red-marked lines (not run by any test).
- [ ] Open **Measures** → Complexity. Find `calculate_order_total`.

**Round 2 — Fix and re-scan**
- [ ] Fix the bugs in `app/inventory.py` (see cheatsheet). Re-run Step 3 + 4. Bug count should drop.
- [ ] Replace the SQL string-joining in `app/database.py` with `?` placeholders. Re-scan.
- [ ] Merge `category_report` and `supplier_report` into one function. Re-scan. Duplications should drop to ~0%.
- [ ] Write tests for `app/reports.py` and `app/security.py`. Re-scan. Coverage should rise.

**Round 3 — Quality Gate**
- [ ] Go to **Quality Gates**, copy "Sonar way", add a condition *Coverage on New Code < 80% = fail*, and assign it to this project.
- [ ] Add a new function without a test, re-scan, and watch the gate turn **Failed**.
- [ ] Add a test for it, re-scan, watch it turn **Passed**.

**Round 4 — Extra**
- [ ] Mark one issue as *Accepted* / *Won't fix* with a comment, and see how it disappears from the open count.
- [ ] Go to **Quality Profiles** → Python, make your own copy, turn off one rule, re-scan and compare.
- [ ] Put this project on GitHub and run the scan automatically on every push (SonarQube shows the steps under *Project → Analysis Method*).

---

## Run the app itself (optional)

```bash
python -m app.main
```

Then try `http://localhost:5000/products` in a browser.
Example of the SQL hole: `http://localhost:5000/products/search?name=' OR '1'='1`

---

## Folder layout

```
app/
  config.py      settings (secrets planted here)
  database.py    SQLite access (SQL injection, return-in-finally)
  security.py    passwords and login (MD5, weak random, back door)
  inventory.py   pricing and stock (complexity, several real bugs)
  reports.py     text reports (copy-paste duplication)
  utils.py       helpers (naming, dead code, swallowed errors)
  main.py        web routes (eval, debug mode)
tests/           tests that cover only ~50% on purpose
sonar-project.properties   tells the scanner what to scan
docker-compose.yml         SonarQube server + scanner
```

---

## If something goes wrong

- **Page at localhost:9000 does not open** — SonarQube is still starting. Wait, or check with `docker logs sonarqube`.
- **Scanner says "Not authorized"** — the token in `.env` is wrong or missing. Make a new one (Step 2).
- **Coverage shows 0%** — you skipped Step 3, or ran it from a different folder. `coverage.xml` must sit next to `sonar-project.properties`.
- **Linux: scanner cannot write `.scannerwork`** — run `chmod -R a+rwx .` in this folder once, then scan again.
- **Some injection problems are not reported** — finding "user input flows into SQL/eval" (called *taint analysis*) is mostly a paid-edition feature. The free Community version still flags those lines as Security Hotspots or with simpler rules.
