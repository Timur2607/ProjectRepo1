from flask import Flask, jsonify, request, session
from . import products

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "dev-secret"  # для учебных целей

    @app.get("/")
    def index():
        return jsonify({"message": "Online Shop API", "routes": ["/products", "/cart"]})

    @app.get("/products")
    def list_products():
        data = [p.__dict__ for p in products.get_all()]
        return jsonify(data)

    @app.post("/cart/add")
    def cart_add():
        pid = int(request.json.get("product_id", 0))
        item = products.find(pid)
        if not item:
            return jsonify({"error": "not found"}), 404
        cart = session.get("cart", [])
        cart.append(item.id)
        session["cart"] = cart
        return jsonify({"ok": True, "cart": cart})

    @app.get("/cart")
    def cart_get():
        cart = session.get("cart", [])
        items = [products.find(pid).__dict__ for pid in cart if products.find(pid)]
        total = sum(i["price"] for i in items)
        return jsonify({"items": items, "total": round(total, 2)})

    return app

app = create_app()