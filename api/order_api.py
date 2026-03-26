from .base_api import BaseAPI
from constants import ORDERS_CREATE, ORDERS_LIST
from helpers import make_order_payload

class OrderAPI(BaseAPI):
    def create_order(self, **kwargs):
        payload = make_order_payload(**kwargs)
        return self.post(ORDERS_CREATE, json=payload, expected_status=201)

    def get_orders(self, params=None, expected_status=200):
        return self.get(ORDERS_LIST, params=params, expected_status=expected_status)