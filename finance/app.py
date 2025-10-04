import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""
    holdings = db.execute("""
        SELECT symbol, SUM(shares) AS total_shares
        FROM transactions
        WHERE user_id = ?
        GROUP BY symbol
        HAVING total_shares > 0
    """, session["user_id"])

    total_value = 0
    portfolio = []
    for holding in holdings:
        symbol = holding["symbol"]
        shares = holding["total_shares"]
        quote = lookup(symbol)
        if quote:
            price = quote["price"]
            total = shares * price
            total_value += total
            portfolio.append({
                "symbol": symbol,
                "shares": shares,
                "price": usd(price),
                "total": usd(total)
            })

    cash_result = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])
    cash = cash_result[0]['cash']
    net_worth = cash + total_value

    return render_template("index.html", portfolio=portfolio, cash=usd(cash), total=usd(net_worth))


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    if request.method == "GET":
        return render_template("buy.html")

    symbol = request.form.get("symbol")
    shares = request.form.get("shares")

    if not symbol:
        return apology("must provide symbol")
    if not shares or not shares.isdigit():
        return apology("must provide valid number of shares")

    shares = int(shares)
    if shares <= 0:
        return apology("must provide positive number of shares")

    stock = lookup(symbol)
    if stock is None:
        return apology("invalid symbol")

    price = stock["price"]
    total = price * shares

    cash_result = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])
    cash = cash_result[0]['cash']

    if cash < total:
        return apology("insufficient funds available")

    db.execute("UPDATE users SET cash = ? WHERE id = ?", cash - total, session["user_id"])
    db.execute("INSERT INTO transactions (user_id, symbol, shares, price, type) VALUES (?, ?, ?, ?, ?)",
               session["user_id"], stock["symbol"], shares, price, "BUY")

    return redirect("/")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    rows = db.execute("SELECT * FROM transactions WHERE user_id = ?", session["user_id"])
    return render_template("history.html", transactions=rows)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""
    session.clear()

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if not username:
            return apology("must provide username", 403)
        if not password:
            return apology("must provide password", 403)

        rows = db.execute("SELECT * FROM users WHERE username = ?", username)

        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], password):
            return apology("invalid username and/or password", 403)

        session["user_id"] = rows[0]["id"]
        return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""
    session.clear()
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote."""
    if request.method == "POST":
        symbol = request.form.get("symbol")
        stock = lookup(symbol)
        if stock is None:
            return apology("Invalid symbol")
        return render_template("quoted.html",
            name=stock["name"],
            symbol=stock["symbol"],
            price=usd(stock["price"]))
    else:
        return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    if request.method == "GET":
        return render_template("register.html")

    username = request.form.get("username")
    password = request.form.get("password")
    confirm_password = request.form.get("confirmation")

    if not username:
        return apology("must provide username", 400)
    if not password:
        return apology("must provide password", 400)
    if not confirm_password:
        return apology("must confirm password", 400)
    if password != confirm_password:
        return apology("passwords must match", 400)

    rows = db.execute("SELECT * FROM users WHERE username = ?", username)
    if rows:
        return apology("username already registered", 400)

    hash_pw = generate_password_hash(password)
    db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", username, hash_pw)
    rows = db.execute("SELECT * FROM users WHERE username = ?", username)
    session["user_id"] = rows[0]["id"]

    return redirect("/")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    if request.method == "GET":
        return render_template("sell.html")

    symbol = request.form.get("symbol")
    shares = request.form.get("shares")

    if not symbol:
        return apology("must provide symbol")
    if not shares or not shares.isdigit():
        return apology("invalid number of shares")

    shares = int(shares)
    if shares <= 0:
        return apology("must provide positive number of shares")

    result = db.execute("""
        SELECT symbol, SUM(CASE WHEN type = 'BUY' THEN shares ELSE -shares END) AS total
        FROM transactions
        WHERE user_id = ? AND symbol = ?
    """, session["user_id"], symbol)

    if not result or result[0]["total"] is None:
        return apology("you don't own any of this stock")

    shares_available = result[0]["total"]
    if shares > shares_available:
        return apology("number of shares differ from amount available")

    stock = lookup(symbol)
    if stock is None:
        return apology("invalid symbol")

    price = stock["price"]
    total = price * shares

    cash_result = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])
    cash = cash_result[0]['cash']

    db.execute("UPDATE users SET cash = ? WHERE id = ?", cash + total, session["user_id"])
    db.execute("INSERT INTO transactions (user_id, symbol, shares, price, type) VALUES (?, ?, ?, ?, ?)",
               session["user_id"], stock["symbol"], -shares, price, "SELL")

    return redirect("/")


@app.route("/cash", methods=["GET", "POST"])
@login_required
def cash():
    """Add cash to balance"""
    if request.method == "GET":
        return render_template("cash.html")

    amount = request.form.get("cash")
    if not amount:
        return apology("must provide amount to add", 403)

    try:
        amount = float(amount)
        if amount <= 0:
            return apology("amount must be positive", 400)
    except:
        return apology("invalid amount", 400)

    cash_result = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])
    cash = cash_result[0]['cash']

    db.execute("UPDATE users SET cash = ? WHERE id = ?", cash + amount, session["user_id"])
    return redirect("/")
