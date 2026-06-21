import allure
import pytest
import requests

from data import ResponseMessages
from helpers import generate_random_string
from urls import USER_URL


@allure.suite('API')
@allure.title('Тесты изменения данных пользователя')
class TestUpdateUser:

    @allure.title('Можно изменить любое поле пользователя с авторизацией')
    @pytest.mark.parametrize(
        'field',
        [
            'email',
            'password',
            'name',
        ]
    )
    def test_update_user_field_with_authorization_success(self, user_token, field):
        new_value = f'{generate_random_string()}@yandex.ru' if field == 'email' else generate_random_string()
        updated_data = {field: new_value}

        response = requests.patch(
            USER_URL,
            json=updated_data,
            headers={'Authorization': user_token}
        )
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True

        if field in ['email', 'name']:
            assert response_body['user'][field] == new_value

    @allure.title('Нельзя изменить любое поле пользователя без авторизации')
    @pytest.mark.parametrize(
        'field',
        [
            'email',
            'password',
            'name',
        ]
    )
    def test_update_user_field_without_authorization_returns_error(self, field):
        new_value = f'{generate_random_string()}@yandex.ru' if field == 'email' else generate_random_string()
        updated_data = {field: new_value}

        response = requests.patch(USER_URL, json=updated_data)
        response_body = response.json()

        assert response.status_code == 401
        assert response_body['success'] is False
        assert response_body['message'] == ResponseMessages.SHOULD_BE_AUTHORISED