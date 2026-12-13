import pytest
import requests
from data import Urls
from helpers import generate_user_data

@pytest.fixture
def user_data():
    payload = generate_user_data()
    tokens = []

    yield payload, tokens

    for token in tokens:
        requests.delete(Urls.USER, headers={'Authorization': token})

@pytest.fixture
def create_user():
    payload = generate_user_data()
    response = requests.post(Urls.REG, json=payload)
    access_token = response.json().get('accessToken')

    yield payload, access_token
    if access_token:
        requests.delete(Urls.USER, headers={'Authorization': access_token})

@pytest.fixture(scope='session')
def valid_ingredients():
    response = requests.get(Urls.INGREDIENTS)
    ingredients_list = response.json().get('data', [])
    ingredients_id = []
    for item in ingredients_list[:2]:
        ingredients_id.append(item['_id'])

    return ingredients_id
 