import pytest
from api.courier_api import CourierAPI
from helpers import make_courier_payload
from constants import BASE_URL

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
    
def register_new_courier_and_return_login_password():
    api = CourierAPI(BASE_URL)
    payload = make_courier_payload()
    response = api.create_courier(payload)
    if response.status_code == 201:
        return [payload["login"], payload["password"], payload["firstName"]]
    return []
