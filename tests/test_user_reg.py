import allure
import pytest
import requests
from data import Urls, ErrorMessages


@allure.suite('Создание пользователя')
class TestUserCreation:
    @allure.title('Создание уникального пользователя')
    def test_unique_user_creation_successfull(self, user_data):
        payload, token = user_data
        response = requests.post(Urls.REG, json=payload)
        body = response.json()
        if body.get('accessToken'):
            token.append(body['accessToken'])

        assert response.status_code == 200
        assert body['success'] is True
        assert 'accessToken' in body
        assert 'refreshToken' in body
        assert body['user']['email'] == payload['email']
        assert body['user']['name'] == payload['name']

    @allure.title('Создание пользователя, который уже существует')
    def test_existing_user_creation_fails(self, create_user):
        payload, token = create_user
        response = requests.post(Urls.REG, json=payload)
        body = response.json()

        assert response.status_code == 403
        assert body['success'] is False
        assert body['message'] == ErrorMessages.USER_EXISTS

    @allure.title('Создание пользователя без одного обязательного поля: {missing_field}')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_user_creation_with_empty_field_fails(self, user_data, missing_field):
        payload, token = user_data
        incomplete_payload = payload.copy()
        incomplete_payload.pop(missing_field)

        response = requests.post(Urls.REG, json=incomplete_payload)
        body = response.json()

        assert response.status_code == 403
        assert body['success'] is False
        assert body['message'] == ErrorMessages.REQUIRED_FIELDS
 