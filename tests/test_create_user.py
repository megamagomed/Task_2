import allure
import requests
import pytest

from urls import CREATE_USER_URL
from helpers import (
    generate_new_user_email,
    generate_new_user_name,
    generate_new_user_password,
)
from data import ERROR_CREATE_USER_MISSING_FIELD, ERROR_CREATE_USER_ALREADY_EXISTS
from api_methods import delete_user

class TestCreateUser:

    @allure.title("Тест на успешное создание пользователя")
    def test_create_user_success(self, user_registration_data):

        with allure.step("Отправка запроса на создание пользователя"):
            response = requests.post(CREATE_USER_URL, data=user_registration_data)
            
        with allure.step("Проверка кода ответа"):
            assert response.status_code == 200

        with allure.step("Проверка тела ответа"):
            with allure.step("Проверка поля success"):
                assert response.json()["success"] == True
            with allure.step("Проверка имени пользователя"):
                assert response.json()["user"]["name"] == user_registration_data["name"]
            with allure.step("Проверка email пользователя"):
                assert (
                    response.json()["user"]["email"] == user_registration_data["email"]
                )

        with allure.step("Удаление созданного пользователя"):
            access_token = response.json()["accessToken"]
            delete_user(access_token)

    @allure.title("Тест на невозможность создания пользователя без обязательного поля")
    @pytest.mark.parametrize(
        "missing_field",
        ["email", "password", "name"],
        ids=["without_email", "without_password", "without_name"],)
    def test_create_user_without_required_field_fail(self, missing_field):
        payload = {
            "email": generate_new_user_email(),
            "password": generate_new_user_password(),
            "name": generate_new_user_name(),
        }

        with allure.step("Удаление обязательного поля"):
            payload.pop(missing_field)
        with allure.step("Отправка запроса на создание пользователя"):
            response = requests.post(CREATE_USER_URL, data=payload)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 403
        with allure.step("Проверка тела ответа"):
            assert response.json()== ERROR_CREATE_USER_MISSING_FIELD
    
    @allure.title("Тест на невозможность создания пользователя, который уже зарегистрирован")
    def test_create_existing_user_fail(self, new_user):
        payload = new_user['payload']

        with allure.step("Отправка запроса на создание дубликата"):
            response = requests.post(CREATE_USER_URL, data=payload)
            
        with allure.step("Проверка кода ответа"):
            assert response.status_code == 403

        with allure.step("Проверка тела ответа"):
                assert response.json() == ERROR_CREATE_USER_ALREADY_EXISTS