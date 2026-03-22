import requests
import random
import string
from constants import BASE_URL, COURIER_CREATE

def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

def make_courier_payload(login=None, password=None, first_name=None):
    return {
        "login": login or generate_random_string(10),
        "password": password or generate_random_string(10),
        "firstName": first_name or generate_random_string(10)
    }

def make_order_payload(first_name=None, last_name=None, address=None, metro_station=None,
                       phone=None, rent_time=None, delivery_date=None, comment=None, color=None):
    return {
        "firstName": first_name or "Иван",
        "lastName": last_name or "Петров",
        "address": address or "ул. Ленина, д.1",
        "metroStation": metro_station or 4,
        "phone": phone or "+7 800 355 35 35",
        "rentTime": rent_time or 5,
        "deliveryDate": delivery_date or "2025-01-01",
        "comment": comment or "Позвонить за час",
        "color": color or []
    }

def register_new_courier_and_return_login_password():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    payload = {"login": login, "password": password, "firstName": first_name}
    response = requests.post(f"{BASE_URL}{COURIER_CREATE}", data=payload)
    if response.status_code == 201:
        return [login, password, first_name]
    return []