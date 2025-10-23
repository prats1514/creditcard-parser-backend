import re

def parse_idfcfirst(statement_text):
    data = {}

    # 1️⃣ Customer Name
    name_match = re.search(r'Customer Name\s*:\s*(.*?)\s*Card Number', statement_text, re.DOTALL)
    data['Customer Name'] = name_match.group(1).strip() if name_match else None

    # 2️⃣ Card Number
    card_match = re.search(r'Card Number\s*([0-9*]+)', statement_text)
    data['Card Number'] = card_match.group(1).strip() if card_match else None

    # 3️⃣ Statement Date and Payment Due Date (dd/mm/yyyy)
    date_matches = re.findall(r'(\d{2}/\d{2}/\d{4})', statement_text)
    data['Statement Period'] = date_matches[0] if date_matches else None
    data['Payment Due Date'] = date_matches[1] if len(date_matches) > 1 else None

    # 4️⃣ Total Amount Due
    total_match = re.search(r'Total Amount Due.*?([\d,]+\.\d{2})', statement_text, re.DOTALL)
    data['Total Amount Due'] = total_match.group(1).strip() if total_match else None

    return {
            "bank": "idfcfirst",
            "data": data
        }

