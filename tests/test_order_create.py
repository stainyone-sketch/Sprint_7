import pytest
import allure
from api.order_api import OrderAPI
from constants import BASE_URL, HTTP_CREATED
from data import COLOR_VARIANTS

@pytest.mark.order_create
@allure.epic("Создание заказа")
class TestOrderCreate:

    @allure.title("Создание заказа – успешно, без цвета")
    def test_create_order_success_no_color(self):
        api = OrderAPI(BASE_URL)
        resp = api.create_order(color=[])
        assert resp.status_code == HTTP_CREATED
        assert "track" in resp.json()

    @pytest.mark.parametrize("colors", COLOR_VARIANTS, ids=[
        "no_color", "black_only", "grey_only", "both_colors"
    ])
    @allure.title("Создание заказа с цветами: {colors}")
    def test_create_order_with_colors(self, colors):
        api = OrderAPI(BASE_URL)
        color_value = colors if colors else []
        resp = api.create_order(color=color_value)
        assert resp.status_code == HTTP_CREATED
        assert "track" in resp.json()
        