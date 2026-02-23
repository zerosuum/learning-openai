def build_messages(stats: dict):
    system_prompt = """
You are a cybersecurity analyst specializing in password strength evaluation.
Classify password strength based on entropy and characteristics.
Be strict and realistic in estimating crack time.
"""

    user_prompt = f"""
Password analysis data:

Length: {stats['length']}
Has Lowercase: {stats['has_lower']}
Has Uppercase: {stats['has_upper']}
Has Digit: {stats['has_digit']}
Has Symbol: {stats['has_symbol']}
Charset Size: {stats['charset_size']}
Entropy Score: {stats['entropy']}

Return structured analysis.
"""

    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]