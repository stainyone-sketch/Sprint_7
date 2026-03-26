from .base_api import BaseAPI
from constants import COURIER_CREATE, COURIER_LOGIN, COURIER_DELETE

class CourierAPI(BaseAPI):
    def create_courier(self, payload, expected_status=201):
        return self.post(COURIER_CREATE, json=payload, expected_status=expected_status)

    def login_courier(self, login, password, expected_status=200):
        return self.post(COURIER_LOGIN, json={"login": login, "password": password}, expected_status=expected_status)

    def delete_courier(self, courier_id, expected_status=200):
        return self.delete(COURIER_DELETE.format(courier_id), expected_status=expected_status)