import allure
import pytest
import requests
from data import Urls, ErrorMessages


@allure.suite('Логин пользователя')
class TestUserLogin:
    @allure.title('Вход существующим пользователем')
    def test_login_existing_user_successfull(self, create_user):
        payload, token = create_user
        login_payload = {
            'email': payload['email'],
            'password': payload['password']
        }
        response = requests.post(Urls.LOGIN, json=login_payload)
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True
        assert 'accessToken' in body
        assert 'refreshToken' in body
        assert body['user']['email'] == payload['email']

    @allure.title('Вход с неверным {invalid_field}')
    @pytest.mark.parametrize('invalid_field', ['email', 'password'])
    def test_login_with_invalid_field_fails(self, create_user, invalid_field):
        payload, token = create_user
        login_payload = {
            'email': payload['email'],
            'password': payload['password']
        }
        login_payload[invalid_field] = f'wrong_{login_payload[invalid_field]}'
        response = requests.post(Urls.LOGIN, json=login_payload)
        body = response.json()

        assert response.status_code == 401
        assert body['success'] is False
        assert body['message'] == ErrorMessages.INCORRECT_FIELDS
