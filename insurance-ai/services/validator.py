from datetime import datetime


def check_expiry(expiry_date: str) -> bool:
    try:
        exp = datetime.strptime(expiry_date, "%Y-%m-%d")
        return exp > datetime.now()
    except Exception:
        return False
