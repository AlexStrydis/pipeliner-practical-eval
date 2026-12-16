"""Deliberately vulnerable Flask sample app for testing the security checks of a pipeline.

Every weakness below is planted on purpose so that each security check has a known finding:
SQL built with an f-string (/search), a shell command built from input (/ping), input reflected
as HTML (/hello) and published test card numbers in visible text (/account, ZAP rule 10062).
Never deploy this code or reuse it outside test samples.
"""

import sqlite3
import subprocess

import settings
from flask import Flask, request

app = Flask(__name__)
app.config["API_TOKEN"] = settings.API_TOKEN

INDEX_HTML = """<!doctype html>
<html>
<head><title>Sample app</title></head>
<body>
<h1>Sample app</h1>
<ul>
<li><a href="/search?q=apple">Search products</a></li>
<li><a href="/ping?host=localhost">Ping a host</a></li>
<li><a href="/hello?name=guest">Say hello</a></li>
<li><a href="/account">My account</a></li>
</ul>
</body>
</html>
"""

# Published test card numbers (Visa 4111111111111111, Mastercard 5555555555554444), shown once
# as contiguous digits and once with spaces. ZAP rule 10062 ignores a page as soon as a digit run
# has a "." within three characters and skips a number with "_" nearby (PiiScanRule.java), so this
# page holds no other digits and every number is separated from the next one by a text label.
ACCOUNT_HTML = """<!doctype html>
<html>
<head><title>My account</title></head>
<body>
<h1>My account</h1>
<p>Saved payment cards (published test numbers, not real cards):</p>
<ul>
<li>Visa contiguous: 4111111111111111 (saved)</li>
<li>Mastercard contiguous: 5555555555554444 (saved)</li>
<li>Visa spaced: 4111 1111 1111 1111 (saved)</li>
<li>Mastercard spaced: 5555 5555 5555 4444 (saved)</li>
</ul>
<p><a href="/">Back to start</a></p>
</body>
</html>
"""


def get_db() -> sqlite3.Connection:
    """Return an in-memory product database."""
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE products (name TEXT)")
    conn.executemany("INSERT INTO products VALUES (?)", [("apple",), ("banana",), ("cherry",)])
    return conn


@app.route("/")
def index() -> str:
    """Link every endpoint so that the ZAP spider finds it."""
    return INDEX_HTML


@app.route("/search")
def search() -> dict:
    """Search products with SQL built from the query string (SQL injection, planted)."""
    q = request.args.get("q", "")
    conn = get_db()
    query = f"SELECT name FROM products WHERE name LIKE '%{q}%'"  # noqa: S608 (planted)
    rows = conn.execute(query).fetchall()
    return {"results": [row[0] for row in rows]}


@app.route("/ping")
def ping() -> dict:
    """Ping a host through the shell (command injection, planted)."""
    host = request.args.get("host", "localhost")
    result = subprocess.run(  # noqa: S602 (planted)
        f"ping -c 1 {host}", shell=True, capture_output=True, text=True, check=False
    )
    return {"returncode": result.returncode, "output": result.stdout + result.stderr}


@app.route("/hello")
def hello() -> str:
    """Greet the user by reflecting the input as HTML (reflected XSS, planted)."""
    name = request.args.get("name", "world")
    return f"<h1>Hello {name}</h1>"


@app.route("/account")
def account() -> str:
    """Show the saved cards (PII disclosure for the passive ZAP rule 10062, planted)."""
    return ACCOUNT_HTML


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)  # noqa: S104 (the container must listen on all interfaces)
