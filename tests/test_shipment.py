from utils.regex_utils import extract_data

def test_extract():
    msg = "Shipment SHP56789 for Order ORD12345 will arrive on 2026-03-30."

    result = extract_data(msg)

    assert result["order_id"] == "ORD12345"
    assert result["shipment_id"] == "SHP56789"
    assert result["delivery_date"] == "2026-03-30"