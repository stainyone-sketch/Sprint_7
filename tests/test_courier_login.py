import pytest
import allure
from api.courier_api import CourierAPI
from constants import BASE_URL, COURIER_LOGIN, HTTP_OK, HTTP_BAD_REQUEST, ERROR_LOGIN_FAILED

@pytest.mark.courier_login
@allure.epic("Логин курьера")
class TestCourierLogin:

    @allure.title("Успешный логин курьера")
    def test_login_courier_success(self, registered_courier):
        api = CourierAPI(BASE_URL)
        resp = api.login_courier(
            registered_courier["login"],
            registered_courier["password"],
            expected_status=HTTP_OK
        )
        assert resp.status_code == HTTP_OK
        assert resp.json()["id"] == registered_courier["id"]

    @allure.title("Логин с неверным паролем")
    def test_login_courier_wrong_password(self, registered_courier):
        api = CourierAPI(BASE_URL)
        resp = api.login_courier(
            registered_courier["login"],
            "wrongpassword",
            expected_status=HTTP_BAD_REQUEST
        )
        assert resp.status_code == HTTP_BAD_REQUEST
        assert resp.json().get("message") == ERROR_LOGIN_FAILED

    @allure.title("Логин с неверным логином")
    def test_login_courier_wrong_login(self, registered_courier):
        api = CourierAPI(BASE_URL)
        resp = api.login_courier(
            "nonexistent",
            registered_courier["password"],
            expected_status=HTTP_BAD_REQUEST
        )
        assert resp.status_code == HTTP_BAD_REQUEST
        assert resp.json().get("message") == ERROR_LOGIN_FAILED

    @allure.title("Логин без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_courier_missing_field(self, registered_courier, missing_field):
        api = CourierAPI(BASE_URL)
        data = {"login": registered_courier["login"], "password": registered_courier["password"]}
        del data[missing_field]
        resp = api.post(COURIER_LOGIN, json=data, expected_status=HTTP_BAD_REQUEST)
        assert resp.status_code == HTTP_BAD_REQUEST
        assert resp.json().get("message") == ERROR_LOGIN_FAILED
        