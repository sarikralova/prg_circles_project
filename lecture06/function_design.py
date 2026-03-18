def analyze_password(password, min_len=8, has_digit=True):
    active_rules = has_digit + 1
    missing_rules = []
    if len(password) < min_len:
        missing_rules.append("min_len")