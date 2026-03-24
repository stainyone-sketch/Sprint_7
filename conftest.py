import pytest
from api.courier_api import CourierAPI
from helpers import register_new_courier_and_return_login_password, make_courier_payload
from constants import BASE_URL

@pytest.fixture
def courier_data():
    """Генерирует случайные данные для курьера (логин, пароль, имя)."""
    return make_courier_payload()

@pytest.fixture
def registered_courier():
    api = CourierAPI(BASE_URL)
    data = register_new_courier_and_return_login_password()
    if not data:
        pytest.fail("Не удалось создать курьера")
    login, password, first_name = data
    resp = api.login_courier(login, password)
    assert resp.status_code == 200, "Не удалось получить id курьера"
    courier_id = resp.json()["id"]
    yield {
        "login": login,
        "password": password,
        "firstName": first_name,
        "id": courier_id
    }
    api.delete_courier(courier_id)
    