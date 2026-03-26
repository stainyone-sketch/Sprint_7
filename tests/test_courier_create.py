import pytest
import allure
from api.courier_api import CourierAPI
from constants import BASE_URL, HTTP_CREATED, HTTP_OK, HTTP_BAD_REQUEST, ERROR_MISSING_DATA, ERROR_DUPLICATE_LOGIN, HTTP_CONFLICT
from helpers import generate_random_string, make_courier_payload

@pytest.mark.courier_create
@allure.epic("Создание курьера")
class TestCourierCreate:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        api = CourierAPI(BASE_URL)
        payload = make_courier_payload()
        resp_create = api.create_courier(payload, expected_status=HTTP_CREATED)
        assert resp_create.status_code == HTTP_CREATED
        assert resp_create.json() == {"ok": True}

        login_resp = api.login_courier(payload["login"], payload["password"], expected_status=HTTP_OK)
        assert login_resp.status_code == HTTP_OK
        assert "id" in login_resp.json()

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_courier_duplicate_login(self):
        api = CourierAPI(BASE_URL)
        login = "duplicate_test_" + generate_random_string(5)
        payload = make_courier_payload(login=login, password="1234", first_name="Test")
        resp1 = api.create_courier(payload, expected_status=HTTP_CREATED)
        assert resp1.status_code == HTTP_CREATED

        resp2 = api.create_courier(payload, expected_status=HTTP_CONFLICT)
        assert resp2.status_code == HTTP_CONFLICT
        assert resp2.json()["message"] == ERROR_DUPLICATE_LOGIN

    @allure.title("Создание курьера – отсутствие обязательного поля (login или password)")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_field(self, missing_field):
        api = CourierAPI(BASE_URL)
        payload = make_courier_payload()
        del payload[missing_field]
        resp = api.create_courier(payload, expected_status=HTTP_BAD_REQUEST)
        assert resp.status_code == HTTP_BAD_REQUEST
        assert resp.json()["message"] == ERROR_MISSING_DATA
        