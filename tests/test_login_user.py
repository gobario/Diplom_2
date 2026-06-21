import allure
import requests

from data import ResponseMessages
from urls import LOGIN_USER_URL


@allure.suite('API')
@allure.title('Тесты логина пользователя')
class TestLoginUser:

    @allure.title('Можно залогиниться существующим пользователем')
    def test_login_existing_user_success(self, user):
        _, user_data = user

        response = requests.post(LOGIN_USER_URL, json={
            'email': user_data['email'],
            'password': user_data['password']
        })
        response_body = response.json()

        assert response.status_code == 200
        assert response_body['success'] is True
        assert response_body['user']['email'] == user_data['email']
        assert response_body['user']['name'] == user_data['name']

    @allure.title('Нельзя залогиниться с неверным логином и паролем')
    def test_login_with_incorrect_email_and_password_returns_error(self):
        response = requests.post(LOGIN_USER_URL, json={
            'email': 'wrong_user@yandex.ru',
            'password': 'wrong_password'
        })
        response_body = response.json()

        assert response.status_code == 401
        assert response_body['success'] is False
        assert response_body['message'] == ResponseMessages.INCORRECT_LOGIN_DATA