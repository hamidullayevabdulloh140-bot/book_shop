import re

def is_valid_name(name: str) -> bool:

    name = name.strip()

    pattern = r"^[A-Za-zА-Яа-яЁё‘ʼ]{2,}$"
    return bool(re.match(pattern, name))

def is_valid_phone(phone: str) -> bool:
        
    phone = phone.strip().replace(" ", "")
    pattern = r"^\+998\d{9}$"
    return bool(re.match(pattern, phone))
