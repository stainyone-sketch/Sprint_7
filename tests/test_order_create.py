import pytest
import allure
from data import COLOR_VARIANTS
from constants import HTTP_CREATED

@pytest.mark.order_create
@allure.epic("Создание заказа")
class TestOrderCreate:

    @allure.title("Создание заказа – успешно, без цвета")
    def test_create_order_success_no_color(self, order_api):
        resp = order_api.create_order(color=[])
        assert resp.status_code == HTTP_CREATED
        assert "track" in resp.json()

    @pytest.mark.parametrize("colors", COLOR_VARIANTS, ids=[
        "no_color", "black_only", "grey_only", "both_colors"
    ])
    @allure.title("Создание заказа с цветами: {colors}")
    def test_create_order_with_colors(self, order_api, colors):
        resp = order_api.create_order(color=colors if colors else [])
        assert resp.status_code == HTTP_CREATED
        assert "track" in resp.json()