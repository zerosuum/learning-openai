import math
import string
from app.modules.password.schema import PasswordAnalysis
from app.modules.password.prompt import build_messages
from app.utils.openrouter import call_password_analysis

def analyze(password: str) -> PasswordAnalysis:
    stats = analyze_password_stats(password)
    stats["crack_time_estimate"] = estimate_crack_time(stats["entropy"])

    messages = build_messages(stats)

    result = call_password_analysis(
        messages=messages,
        response_format=PasswordAnalysis
    )

    return result
    
def analyze_password_stats(password: str) -> dict:
    length = len(password)

    has_lower = any(c in string.ascii_lowercase for c in password)
    has_upper = any(c in string.ascii_uppercase for c in password)
    has_digit = any(c in string.digits for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    charset_size = 0

    if has_lower:
        charset_size += 26
    if has_upper:
        charset_size += 26
    if has_digit:
        charset_size += 10
    if has_symbol:
        charset_size += 32  # approximate symbol set size

    entropy = 0
    if charset_size > 0:
        entropy = length * math.log2(charset_size)

    return {
        "length": length,
        "has_lower": has_lower,
        "has_upper": has_upper,
        "has_digit": has_digit,
        "has_symbol": has_symbol,
        "charset_size": charset_size,
        "entropy": round(entropy, 2),
    }

def estimate_crack_time(entropy: float) -> str:
    if entropy < 28:
        return "less than a second"
    elif entropy < 36:
        return "seconds"
    elif entropy < 60:
        return "minutes to hours"
    elif entropy < 80:
        return "days to months"
    elif entropy < 100:
        return "years"
    else:
        return "millions of years"