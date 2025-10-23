import re

def parse_axis(statement_text):
    data = {}

    # Customer Name
    name_match = re.search(r'^\s*([A-Z ]+)\nB-[0-9A-Z ]+', statement_text, re.MULTILINE)
    data['Customer Name'] = name_match.group(1).strip() if name_match else None

    # Card Number
    card_match = re.search(r'(\d{8}\*{4}\d{4})', statement_text)
    data['Card Number'] = card_match.group(1) if card_match else None

    # Statement Period & Payment Due Date
    period_match = re.search(
        r'Statement Period\s+Payment Due Date.*?\n.*?(\d{2}/\d{2}/\d{4}\s*-\s*\d{2}/\d{2}/\d{4})\s+(\d{2}/\d{2}/\d{4})',
        statement_text, re.DOTALL
    )
    if period_match:
        data['Statement Period'] = period_match.group(1).strip()
        data['Payment Due Date'] = period_match.group(2).strip()
    else:
        data['Statement Period'] = None
        data['Payment Due Date'] = None

    # Total Amount Due: robust capture before first alphabet after number
    total_match = re.search(r'Total Payment Due.*?\n\s*([\d,\.]+)', statement_text)
    if total_match:
        amount = total_match.group(1).strip()
        # Remove any trailing non-digit characters (if extraction is messy)
        amount = re.match(r'[\d,\.]+', amount).group()
        data['Total Amount Due'] = amount
    else:
        data['Total Amount Due'] = None

    return {
        "bank": "axis",
        "data": data
    }
