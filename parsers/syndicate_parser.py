import re

def parse_syndicate(text):
    data = {}

    # 1️⃣ Extract Customer Name
    name_match = re.search(r'Name\s*MR\.?\s*([A-Z ]+)', text, re.IGNORECASE)
    if name_match:
        data["Customer Name"] = "Mr. " + name_match.group(1).title()
    else:
        data["Customer Name"] = None

    # 2️⃣ Extract Card Number
    card_match = re.search(r'Credit Card No\s*(\d{4} XXXX XXXX \d{4})', text)
    if card_match:
        data["Card Number"] = card_match.group(1)
    else:
        data["Card Number"] = None

    # 3️⃣ Extract Statement Date and Payment Due Date (format: 2 digits + space + 3 letters + space + 4 digits)
    date_matches = re.findall(r'\b\d{2}\s[A-Z]{3}\s\d{4}\b', text)
    if date_matches:
        data["Statement Period"] = date_matches[0]       # First date = Statement Date
        data["Payment Due Date"] = date_matches[1] if len(date_matches) > 1 else None
    else:
        data["Statement Period"] = None
        data["Payment Due Date"] = None

    # 4️⃣ Extract Total Payment Due from the line **after card number**
    # Pattern: CARDNUMBER  TOTALAMT  MINAMT
    if data["Card Number"]:
        total_match = re.search(
            rf"{re.escape(data['Card Number'])}\s+([\d,]+\.\d{{2}})\s+([\d,]+\.\d{{2}})",
            text
        )
        if total_match:
            data["Total Amount Due"] = total_match.group(1)
        else:
            data["Total Amount Due"] = None
    else:
        data["Total Amount Due"] = None

    return {
    "bank": "syndicate",
    "data": data
}


# Example usage:
syndicate_text = """PASTE YOUR SYNDICATE STATEMENT TEXT HERE"""
parsed_data = parse_syndicate(syndicate_text)
print(parsed_data)
