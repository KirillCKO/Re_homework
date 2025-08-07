import re

def format_phone(phone):
    pattern = re.compile(
        r"(?:\+7|8)?\s*\(?(\d{3})\)?[\s\-]?(\d{3})[\s\-]?(\d{2})[\s\-]?(\d{2})(?:.*?(доб\.?|ext\.?)\s*(\d+))?"
    )
    match = pattern.search(phone)
    if not match:
        return phone
    groups = match.groups()
    result = f"+7({groups[0]}){groups[1]}-{groups[2]}-{groups[3]}"
    if groups[5]:
        result += f" доб.{groups[5]}"
    return result
