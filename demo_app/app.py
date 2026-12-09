"""Demo shop: login, products, cart, checkout, registration and a JSON API."""

from __future__ import annotations

import re
from typing import Any

from flask import (
    Flask,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.wrappers import Response

from demo_app.data import API_TOKEN_PREFIX, PRODUCTS, USERS, Product

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.IGNORECASE)
ZIP_RE = re.compile(r"^\d{5,6}$")

_orders: list[dict[str, Any]] = []


def find_product(product_id: int) -> Product | None:
    return next((p for p in PRODUCTS if p["id"] == product_id), None)


def search_products(query: str = "", category: str = "") -> list[Product]:
    query = query.strip().lower()
    return [
        p
        for p in PRODUCTS
        if (not query or query in p["name"].lower()) and (not category or p["category"] == category)
    ]


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "demo-only-secret"

    def logged_in() -> bool:
        return "user" in session

    def cart_items() -> list[Product]:
        items = [find_product(i) for i in session.get("cart", [])]
        return [p for p in items if p is not None]

    @app.get("/")
    def home() -> Response | str:
        return render_template("home.html")

    # ---------- Login ----------
    @app.route("/login", methods=["GET", "POST"])
    def login() -> Response | str:
        error = ""
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "")
            if not username:
                error = "Username is required"
            elif not password:
                error = "Password is required"
            elif username not in USERS or USERS[username][0] != password:
                error = "Invalid username or password"
            elif USERS[username][1]:
                error = "This user has been locked out"
            else:
                session["user"] = username
                session["cart"] = []
                return redirect(url_for("products"))
        return render_template("login.html", error=error)

    @app.get("/logout")
    def logout() -> Response:
        session.clear()
        return redirect(url_for("login"))

    # ---------- Products ----------
    @app.get("/products")
    def products() -> Response | str:
        if not logged_in():
            return redirect(url_for("login"))
        found = search_products(request.args.get("q", ""), request.args.get("category", ""))
        return render_template(
            "products.html",
            products=found,
            q=request.args.get("q", ""),
            category=request.args.get("category", ""),
            cart_count=len(session.get("cart", [])),
        )

    # ---------- Cart ----------
    @app.post("/cart/add/<int:product_id>")
    def cart_add(product_id: int) -> Response:
        if not logged_in():
            return redirect(url_for("login"))
        if find_product(product_id):
            session["cart"] = [*session.get("cart", []), product_id]
        return redirect(request.referrer or url_for("products"))

    @app.post("/cart/remove/<int:product_id>")
    def cart_remove(product_id: int) -> Response:
        cart: list[int] = list(session.get("cart", []))
        if product_id in cart:
            cart.remove(product_id)
        session["cart"] = cart
        return redirect(url_for("cart"))

    @app.get("/cart")
    def cart() -> Response | str:
        if not logged_in():
            return redirect(url_for("login"))
        items = cart_items()
        total = round(sum(p["price"] for p in items), 2)
        return render_template("cart.html", items=items, total=total)

    # ---------- Checkout ----------
    @app.route("/checkout", methods=["GET", "POST"])
    def checkout() -> Response | str:
        if not logged_in():
            return redirect(url_for("login"))
        if not cart_items():
            return redirect(url_for("cart"))
        errors: dict[str, str] = {}
        values = {k: request.form.get(k, "").strip() for k in ("first", "last", "email", "zip")}
        if request.method == "POST":
            if not values["first"]:
                errors["first"] = "First name is required"
            if not values["last"]:
                errors["last"] = "Last name is required"
            if not EMAIL_RE.match(values["email"]):
                errors["email"] = "Enter a valid email address"
            if not ZIP_RE.match(values["zip"]):
                errors["zip"] = "Zip code must be 5 or 6 digits"
            if not errors:
                items = cart_items()
                order = {
                    "id": 1000 + len(_orders) + 1,
                    "user": session["user"],
                    "items": [p["id"] for p in items],
                    "total": round(sum(p["price"] for p in items), 2),
                }
                _orders.append(order)
                session["cart"] = []
                return render_template("complete.html", order=order)
        total = round(sum(p["price"] for p in cart_items()), 2)
        return render_template("checkout.html", errors=errors, values=values, total=total)

    # ---------- Registration (form validation) ----------
    @app.route("/register", methods=["GET", "POST"])
    def register() -> Response | str:
        errors: dict[str, str] = {}
        values = {
            k: request.form.get(k, "").strip()
            for k in ("username", "email", "password", "confirm", "age")
        }
        if request.method == "POST":
            if len(values["username"]) < 4:
                errors["username"] = "Username must be at least 4 characters"
            if not EMAIL_RE.match(values["email"]):
                errors["email"] = "Enter a valid email address"
            password = values["password"]
            if len(password) < 8 or not any(c.isdigit() for c in password):
                errors["password"] = "Password needs 8+ characters and a number"
            if values["confirm"] != password:
                errors["confirm"] = "Passwords do not match"
            if not values["age"].isdigit() or not 18 <= int(values["age"]) <= 100:
                errors["age"] = "Age must be between 18 and 100"
            if not request.form.get("terms"):
                errors["terms"] = "You must accept the terms"
            if not errors:
                return render_template("registered.html", username=values["username"])
        return render_template("register.html", errors=errors, values=values)

    # ---------- JSON API ----------
    @app.get("/api/health")
    def api_health() -> Response:
        return jsonify(status="ok")

    @app.get("/api/products")
    def api_products() -> Response:
        found = search_products(request.args.get("q", ""), request.args.get("category", ""))
        return jsonify(count=len(found), products=found)

    @app.get("/api/products/<int:product_id>")
    def api_product(product_id: int) -> tuple[Response, int] | Response:
        product = find_product(product_id)
        if product is None:
            return jsonify(error="Product not found"), 404
        return jsonify(product)

    @app.post("/api/login")
    def api_login() -> tuple[Response, int] | Response:
        body = request.get_json(silent=True) or {}
        username, password = body.get("username", ""), body.get("password", "")
        user = USERS.get(username)
        if user is None or user[0] != password:
            return jsonify(error="Invalid credentials"), 401
        if user[1]:
            return jsonify(error="User is locked out"), 403
        return jsonify(token=f"{API_TOKEN_PREFIX}{username}")

    @app.post("/api/orders")
    def api_orders() -> tuple[Response, int] | Response:
        auth = request.headers.get("Authorization", "")
        if not auth.startswith(f"Bearer {API_TOKEN_PREFIX}"):
            return jsonify(error="Unauthorized"), 401
        body = request.get_json(silent=True) or {}
        ids = body.get("items")
        if not isinstance(ids, list) or not ids:
            return jsonify(error="items must be a non-empty list"), 400
        found = [find_product(i) for i in ids if isinstance(i, int)]
        if len(found) != len(ids) or any(p is None for p in found):
            return jsonify(error="Unknown product in items"), 400
        total = round(sum(p["price"] for p in found if p), 2)
        order = {"id": 1000 + len(_orders) + 1, "items": ids, "total": total}
        _orders.append(order)
        return jsonify(order), 201

    return app


app = create_app()
