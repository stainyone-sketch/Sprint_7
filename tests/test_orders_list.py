import pytest
import allure
from api.order_api import OrderAPI
from constants import BASE_URL, HTTP_OK

@pytest.mark.orders_list
@allure.epic("Список заказов")
class TestOrdersList:

    @allure.title("Получение списка заказов без фильтров")
    def test_orders_list_success(self):
        api = OrderAPI(BASE_URL)
        resp = api.get_orders()
        assert resp.status_code == HTTP_OK
        assert "orders" in resp.json()
        assert isinstance(resp.json()["orders"], list)
        