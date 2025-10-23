import re

def parse_icici(text):
    data = {}

    # Customer Name
    # Customer Name — first line after 'Customer Name'
    name_match = re.search(r'Card Account No\s*\n([A-Z .]+)', text)
    data['Customer Name'] = name_match.group(1).strip() if name_match else None


    # Card Number
    card_match = re.search(r'Card Number\s*:\s*([\dX ]+)', text)
    data['Card Number'] = card_match.group(1).strip() if card_match else None

    # Statement Period
    period_match = re.search(r'Statement Period\s*:\s*From\s*([\d/]+)\s*to\s*([\d/]+)', text)
    if period_match:
        data['Statement Period'] = f"{period_match.group(1)} to {period_match.group(2)}"
    else:
        data['Statement Period'] = None

    # Payment Due Date
    due_match = re.search(r'Due Date\s*:\s*([\d/]+)', text)
    data['Payment Due Date'] = due_match.group(1).strip() if due_match else None

    # Total Amount Due — pick the last number after 'Your Total Amount Due'
    total_match = re.search(r'Your Total Amount Due\s*\n.*\|\s*([\d,]+\.\d+)\s*\|?\s*([\d,]+\.\d+)', text)
    data['Total Amount Due'] = total_match.group(2).strip() if total_match else None

    return {
        "bank": "icici",
        "data": data
    }
