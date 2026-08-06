class OrderService:
    def calculate_order_total(self, items):
        return round(sum(item.get("price", 0) * item.get("quantity", 1) for item in items), 2)
