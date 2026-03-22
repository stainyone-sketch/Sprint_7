import requests
import allure

class BaseAPI:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    @allure.step("GET {endpoint}")
    def get(self, endpoint, params=None, expected_status=None):
        url = f"{self.base_url}{endpoint}"
        response = self.session.get(url, params=params)
        if expected_status is not None:
            assert response.status_code == expected_status, \
                f"Ожидался статус {expected_status}, получен {response.status_code}"
        allure.attach(response.text, name="Response", attachment_type=allure.attachment_type.TEXT)
        return response

    @allure.step("POST {endpoint}")
    def post(self, endpoint, json=None, data=None, expected_status=None):
        url = f"{self.base_url}{endpoint}"
        response = self.session.post(url, json=json, data=data)
        if expected_status is not None:
            assert response.status_code == expected_status, \
                f"Ожидался статус {expected_status}, получен {response.status_code}"
        allure.attach(response.text, name="Response", attachment_type=allure.attachment_type.TEXT)
        return response

    @allure.step("PUT {endpoint}")
    def put(self, endpoint, json=None, data=None, expected_status=None):
        url = f"{self.base_url}{endpoint}"
        response = self.session.put(url, json=json, data=data)
        if expected_status is not None:
            assert response.status_code == expected_status, \
                f"Ожидался статус {expected_status}, получен {response.status_code}"
        allure.attach(response.text, name="Response", attachment_type=allure.attachment_type.TEXT)
        return response

    @allure.step("DELETE {endpoint}")
    def delete(self, endpoint, expected_status=None):
        url = f"{self.base_url}{endpoint}"
        response = self.session.delete(url)
        if expected_status is not None:
            assert response.status_code == expected_status, \
                f"Ожидался статус {expected_status}, получен {response.status_code}"
        allure.attach(response.text, name="Response", attachment_type=allure.attachment_type.TEXT)
        return response