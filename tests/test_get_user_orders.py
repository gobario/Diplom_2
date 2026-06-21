import allure
import requests

from data import ResponseMessages
from urls import ORDERS_URL


@allure.suite('API')
@allure.title('Тесты получения заказов пользователя')
class TestGetUserOrders:

    @allure.title('Авторизованный пользователь может получить свои заказы')
    def test_get_user_orders_with_authorization_success(self, user_token, ingredient_ids):
        # Сначала создаём заказ
        requests.post(
            ORDERS_URL,
            json={'ingredients': ingredient_ids},
            headers={'Authorization': user_token}
        )

        # Получаем список заказов
        response = requests.get(
            ORDERS_URL,
            headers={'Authorization': user_token}
        )
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert len(response_body['orders']) > 0

    @allure.title('Неавторизованный пользователь не может получить свои заказы')
    def test_get_user_orders_without_authorization_returns_error(self):
        response = requests.get(ORDERS_URL)
        response_body = response.json()

        assert response.status_code == 401
        assert response_body['success'] is False
        assert response_body['message'] == ResponseMessages.SHOULD_BE_AUTHORISED