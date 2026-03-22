import pytest
import allure
from constants import HTTP_OK

@pytest.mark.orders_list
@allure.epic("Список заказов")
class TestOrdersList:

    @allure.title("Получение списка заказов без фильтров")
    def test_orders_list_success(self, order_api):
        resp = order_api.get_orders()
        assert resp.status_code == HTTP_OK
        assert "orders" in resp.json()
        assert isinstance(resp.json()["orders"], list)