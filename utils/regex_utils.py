import re

def extract_data(message):
    order = re.search(r"ORD\d+", message)
    shipment = re.search(r"SHP\d+", message)
    date = re.search(r"\d{4}-\d{2}-\d{2}", message)

    return {
        "order_id": order.group() if order else None,
        "shipment_id": shipment.group() if shipment else None,
        "delivery_date": date.group() if date else None
    }