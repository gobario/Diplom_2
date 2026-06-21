import allure
import requests

from data import ResponseMessages
from urls import ORDERS_URL


@allure.suite('API')
@allure.title('Тесты создания заказа')
class TestCreateOrder:

    @allure.title('Можно создать заказ с авторизацией')
    def test_create_order_with_authorization_success(self, user_token, ingredient_ids):
        response = requests.post(
            ORDERS_URL,
            json={'ingredients': ingredient_ids},
            headers={'Authorization': user_token}
        )
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert response_body['order']['number'] is not None

    @allure.title('Можно создать заказ без авторизации')
    def test_create_order_without_authorization_success(self, ingredient_ids):
        response = requests.post(
            ORDERS_URL,
            json={'ingredients': ingredient_ids}
        )
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert response_body['order']['number'] is not None

    @allure.title('Можно создать заказ с ингредиентами')
    def test_create_order_with_ingredients_success(self, ingredient_ids):
        response = requests.post(
            ORDERS_URL,
            json={'ingredients': ingredient_ids}
        )
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert response_body['order']['number'] is not None

    @allure.title('Нельзя создать заказ без ингредиентов')
    def test_create_order_without_ingredients_returns_error(self):
        response = requests.post(
            ORDERS_URL,
            json={'ingredients': []}
        )
        response_body = response.json()

        assert response.status_code == 400
        assert response_body['success'] is False
        assert response_body['message'] == ResponseMessages.INGREDIENT_IDS_REQUIRED

    @allure.title('Нельзя создать заказ с неверным хешем ингредиента')
    def test_create_order_with_invalid_ingredient_hash_returns_error(self):
        response = requests.post(
        ORDERS_URL,
        json={'ingredients': ['invalid_ingredient_hash']}
        )

        assert response.status_code == 500
        assert ResponseMessages.INTERNAL_SERVER_ERROR in response.text