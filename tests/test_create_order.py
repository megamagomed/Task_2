import allure

from api_methods import login_user, create_order
from helpers import choose_ingredients_for_order, generate_wrong_ingredient_id
from data import ERROR_NO_INGREDIENTS

class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_authorization_and_ingredients_success(self, new_user):

        with allure.step("Отправка запроса на логин"):
            response_login = login_user(new_user["payload"])
            

        with allure.step("Подготовка данных для запроса"):
            access_token = response_login.json()["accessToken"]
            ingredients = choose_ingredients_for_order()
            order_payload = {"ingredients": ingredients}

        with allure.step("Отправка запрса на создание заказа"):
            response = create_order(order_payload, access_token)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 200

        with allure.step("Проверкка тела ответа"):
            assert response.json()["success"] is True
            assert response.json()["name"] is not None
            assert isinstance(response.json()["name"], str)
            assert response.json()["order"]["number"] is not None
            assert isinstance(response.json()["order"]["number"], int)

    @allure.title("Создание заказа без авторизации с ингредиентами")
    def test_create_order_without_authorization_and_ingredients_success(self):
        
        with allure.step("Подготовка данных для запроса"):
            ingredients = choose_ingredients_for_order()
            order_payload = {"ingredients": ingredients}

        with allure.step("Отправка запрса на создание заказа"):
            response = create_order(order_payload)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 200

        with allure.step("Проверкка тела ответа"):
            assert response.json()["success"] is True
            assert response.json()["name"] is not None
            assert isinstance(response.json()["name"], str)
            assert response.json()["order"]["number"] is not None
            assert isinstance(response.json()["order"]["number"], int)

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_fail(self):

        with allure.step("Подготовка данных для запроса"):
            order_payload = {"ingredients": ""}

        with allure.step("Отправка запрса на создание заказа"):
            response = create_order(order_payload)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 400
        
        with allure.step("Проверкка тела ответа"):
            assert response.json() == ERROR_NO_INGREDIENTS
            
    @allure.title("Создание заказа с неверным ингредиентом")
    def test_create_order_with_wrong_ingredients_fail(self):

        with allure.step("Подготовка данных для запроса"):
            order_payload = {"ingredients": generate_wrong_ingredient_id()}

        with allure.step("Отправка запрса на создание заказа"):
            response = create_order(order_payload)
        
        with allure.step("Проверка кода ответа"):
            assert response.status_code == 500
            assert "Internal Server Error" in response.text

        
