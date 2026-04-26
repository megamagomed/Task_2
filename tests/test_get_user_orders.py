import allure

from api_methods import login_user, create_order, get_user_orders_info
from helpers import choose_ingredients_for_order
from data import ERROR_GET_USER_ORDERS_INFO_WITHOUT_AUTHORIZATION


class TestGetUserOrders:

    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_authorized_user_orders_success(self, new_user):
        
        with allure.step("Отправка запроса на логин"):
            response_login = login_user(new_user["payload"])
            
        with allure.step("Подготовка данных для запроса на создание заказа"):
            access_token = response_login.json()["accessToken"]
            ingredients = choose_ingredients_for_order()
            order_payload = {"ingredients": ingredients}

        with allure.step("Отправка запроса на создание заказа"):
            response_create_order = create_order(order_payload, access_token)
            assert response_create_order.status_code == 200
            
        with allure.step("Отправка запроса на получение информации о заказе"):
            response_get_info = get_user_orders_info(access_token)
        with allure.step("Проверка кода ответа"):
            assert response_get_info.status_code == 200

        with allure.step("Проверка тела ответа"):
            orders = response_get_info.json()['orders']
            assert response_get_info.json()["success"] == True
            assert orders[0]['ingredients'] == ingredients
            assert orders[0]['_id'] != ""
            assert orders[0]['status'] == 'done'
            assert orders[0]['number'] == response_create_order.json()['order']['number']
    
    @allure.title("Получение заказов без авторизации")
    def test_get_unauthorized_user_orders_fail(self):
        with allure.step("Подготовка данных для запроса на создание заказа"):
            ingredients = choose_ingredients_for_order()
            order_payload = {"ingredients": ingredients}

        with allure.step("Отправка запроса на создание заказа"):
            response_create_order =create_order(order_payload)

        with allure.step("Отправка запроса на получение информации о заказе"):
            response_get_info = get_user_orders_info()
        
        with allure.step("Проверка кода ответа"):
            assert response_get_info.status_code == 401

        with allure.step("Проверка тела ответа"):
            assert response_get_info.json() == ERROR_GET_USER_ORDERS_INFO_WITHOUT_AUTHORIZATION
