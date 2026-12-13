import allure
import requests
from data import Urls, DataHash, ErrorMessages


@allure.suite('Создание заказа')
class TestCreateOrder:
    @allure.title('Создание заказа с авторизацией и с ингредиентами')
    def test_auth_creating_order_w_ingredients_successfull(self, create_user, valid_ingredients):
        data, token = create_user
        headers = {'Authorization': token}
        payload = {'ingredients': valid_ingredients}

        response = requests.post(Urls.ORDER, json=payload, headers=headers)
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True
        assert 'order' in body
        assert isinstance(body['order']['number'], int)

    @allure.title('Создание заказа без авторизации и с ингредиентами')
    def test_unauth_creating_order_w_ingredients_successfull(self, valid_ingredients):
        payload = {'ingredients': valid_ingredients}
        response = requests.post(Urls.ORDER, json=payload)
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True
        assert 'order' in body

    @allure.title('Создание заказа с ингредиентами (проверка ингредиентов)')
    def test_create_order_w_ing_returns_burger_name(self, create_user, valid_ingredients):
        data, token = create_user
        headers = {'Authorization': token}
        payload = {'ingredients': valid_ingredients}

        response = requests.post(Urls.ORDER, json=payload, headers=headers)
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True
        assert body['name']

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients_fails(self, create_user):
        data, token = create_user
        headers = {'Authorization': token}
        payload = {'ingredients': []}

        response = requests.post(Urls.ORDER, json=payload, headers=headers)
        body = response.json()

        assert response.status_code == 400
        assert body['success'] is False
        assert body['message'] == ErrorMessages.NO_INGREDIENTS

    @allure.title('Создание заказа с неверным хешем ингредиентов')
    def test_create_order_w_invalid_hash_fails(self, create_user):
        data, token = create_user
        headers = {'Authorization': token}
        payload = {'ingredients': [DataHash.INVALID_ING_HASH]}

        response = requests.post(Urls.ORDER, json=payload, headers=headers)

        assert response.status_code == 500
 