import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.regex_utils import extract_data

def test_extract():
    
    msg = input("Enter shipment message: ")

    result = extract_data(msg)

    print("\nExtracted Data:")
    print(result)

if __name__ == "__main__":
    test_extract()