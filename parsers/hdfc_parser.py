import re

def parse_hdfc(statement_text):
    data = {}

    # Customer Name
    name_match = re.search(r'([A-Z ]{3,})\s+Statement for HDFC Bank Credit Card', statement_text)
    data['Customer Name'] = name_match.group(1).strip() if name_match else None

    # Card Number
    card_match = re.search(r'Card No[:\s]*([\dXx\s]{12,19})', statement_text)
    data['Card Number'] = card_match.group(1).strip() if card_match else None

    # Statement Date
    statement_date_match = re.search(r'Statement Date[:\s]*([\d/]+)', statement_text)
    data['Statement Period'] = statement_date_match.group(1).strip() if statement_date_match else None

    # ✅ Payment Due Date — pick date that appears *after* "Payment Due Date" text
    due_date_match = re.search(r'Payment Due Date.*?(\d{2}/\d{2}/\d{4})', statement_text, re.DOTALL)
    data['Payment Due Date'] = due_date_match.group(1) if due_date_match else None

    # Total Amount Due — the amount just after due date
    total_due_match = re.search(r'Payment Due Date.*?\d{2}/\d{2}/\d{4}\s+([\d,]+\.\d{2})', statement_text, re.DOTALL)
    data['Total Amount Due'] = total_due_match.group(1) if total_due_match else None

    return {
        "bank": "hdfc",
        "data": data
    }
