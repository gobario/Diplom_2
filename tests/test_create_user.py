import allure
import pytest
import requests

from data import ResponseMessages
from helpers import generate_user_data, delete_user
from urls import REGISTER_USER_URL


@allure.suite('API')
@allure.title('Тесты создания пользователя')
class TestCreateUser:

    @allure.title('Можно создать уникального пользователя')
    def test_create_unique_user_success(self):
        user_data = generate_user_data()

        response = requests.post(REGISTER_USER_URL, json=user_data)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert response_body['user']['email'] == user_data['email']
        assert response_body['user']['name'] == user_data['name']

        delete_user(response_body['accessToken'])

    @allure.title('Нельзя создать пользователя, который уже зарегистрирован')
    def test_create_existing_user_returns_error(self, user):
        _, user_data = user

        response = requests.post(REGISTER_USER_URL, json=user_data)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body['success'] is False
        assert response_body['message'] == ResponseMessages.USER_ALREADY_EXISTS

    @allure.title('Нельзя создать пользователя без обязательного поля')
    @pytest.mark.parametrize(
        'missing_field',
        [
            'email',
            'password',
            'name',
        ]
    )
    def test_create_user_without_required_field_returns_error(self, missing_field):
        user_data = generate_user_data()
        user_data.pop(missing_field)

        response = requests.post(REGISTER_USER_URL, json=user_data)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body['success'] is False
        assert response_body['message'] == ResponseMessages.REQUIRED_FIELDS