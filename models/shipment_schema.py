def validate_data(data):
    if not data["order_id"]:
        return False, "Order ID missing"

    if not data["shipment_id"]:
        return False, "Shipment ID missing"

    if not data["delivery_date"]:
        return False, "Delivery date missing"

    return True, "Valid"