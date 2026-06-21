import pytest

from helpers import create_user, delete_user, get_ingredients


@pytest.fixture
def user():
    response, user_data = create_user()
    access_token = response.json()['accessToken']

    yield response, user_data

    delete_user(access_token)


@pytest.fixture
def user_token(user):
    response, _ = user

    return response.json()['accessToken']


@pytest.fixture
def ingredient_ids():
    ingredients = get_ingredients()

    return [ingredients[0]['_id'], ingredients[1]['_id']]