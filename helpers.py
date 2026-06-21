import random
import string

import requests

from urls import REGISTER_USER_URL, USER_URL, INGREDIENTS_URL


def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


def generate_user_data():
    random_string = generate_random_string()

    return {
        'email': f'{random_string}@yandex.ru',
        'password': f'password_{random_string}',
        'name': f'User {random_string}'
    }


def create_user():
    user_data = generate_user_data()
    response = requests.post(REGISTER_USER_URL, json=user_data)

    return response, user_data


def delete_user(access_token):
    requests.delete(
        USER_URL,
        headers={'Authorization': access_token}
    )


def get_ingredients():
    response = requests.get(INGREDIENTS_URL)

    return response.json()['data']