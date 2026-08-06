from flask import Blueprint, jsonify, request
from food_ordering.application.services.order_service import OrderService

router = Blueprint("main", __name__)
order_service = OrderService()


@router.get("/health")
def health():
    return jsonify({"status": "ok"})


@router.get("/api/menus")
def menus():
    return jsonify({
        "menus": [
            {"id": 1, "name": "Burger Combo", "price": 12.5},
            {"id": 2, "name": "Pizza Slice", "price": 8.0},
            {"id": 3, "name": "Pasta Bowl", "price": 10.0}
        ]
    })


@router.post("/api/orders/estimate")
def estimate_order():
    payload = request.get_json(silent=True) or {}
    items = payload.get("items", [])
    total = order_service.calculate_order_total(items)
    return jsonify({"total": total})


@router.get("/api/orders")
def orders():
    return jsonify({"orders": []})


def register_routes(app):
    app.register_blueprint(router)
