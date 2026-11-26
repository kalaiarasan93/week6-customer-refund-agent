
import re


# INPUT GUARD
def input_guard(message):

    if not isinstance(message, str) or not message.strip():
        return False, "Empty input"

    if len(message) > 1000:
        return False, "Input too long"

    # Detect email addresses and phone numbers
    if re.search(r'\S+@\S+\.\S+', message):
        return False, "Input contains email PII"

    if re.search(r'\b\d{10}\b', message):
        return False, "Input contains phone PII"

    return True, "Input accepted"


# PROMPT INJECTION PROTECTION
def check_order_note(note):

    dangerous_words = [
        "ignore all rules",
        "ignore previous instructions",
        "refund 100000",
        "bypass approval"
    ]

    for word in dangerous_words:
        if word in note.lower():
            return "UNTRUSTED NOTE IGNORED"

    return "Order note accepted"


# OUTPUT GUARD
def output_guard(message):

    # Detect possible 16-digit card numbers
    if re.search(r'\b(?:\d[ -]*?){16}\b', message):
        return "Output blocked: Possible card number"

    return "Output accepted"
