import allure
import pytest

from api_methods import update_user_info, login_user
from helpers import (
    generate_new_user_email,
    generate_new_user_password,
    generate_new_user_name,
)
from data import ERROR_UPDATE_USER_INFO_WITHOUT_AUTHORIZATION


class TestUpdateUserInformation:

    @allure.title("Тест на апдейт name и email")
    @pytest.mark.parametrize(
        "field_to_update, new_value",
        [
            ("email", generate_new_user_email),
            ("name", generate_new_user_name),
        ],
        ids=["update_email", "update_name"],
    )
    def test_update_user_name_and_email_with_authorization_success(
        self, new_user, field_to_update, new_value
    ):

        with allure.step("подготовка данных для апдейта"):
            update_payload = {
                field_to_update: new_value(),
            }
            access_token = new_user["response"].json()["accessToken"]

        with allure.step("Отправка запроса на апдейт"):
            response = update_user_info(update_payload, access_token)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 200

        with allure.step("Проверка тела ответа"):
            assert response.json()["success"] == True
            assert (
                response.json()["user"][field_to_update]
                != new_user["response"].json()["user"][field_to_update]
            )

            assert (
                response.json()["user"][field_to_update]
                == update_payload[field_to_update]
            )

    @allure.title("Тест на апдейт password")
    def test_update_user_password_with_authorization_success(self, new_user):

        with allure.step("подготовка данных для апдейта"):
            update_payload = {
                "password": generate_new_user_password(),
            }
            access_token = new_user["response"].json()["accessToken"]

        with allure.step("Отправка запроса на апдейт"):
            response = update_user_info(update_payload, access_token)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 200

        with allure.step("Проверка тела ответа"):
            assert response.json()["success"] == True
            assert (
                response.json()["user"]["email"]
                == new_user["response"].json()["user"]["email"]
            )
            assert (
                response.json()["user"]["name"]
                == new_user["response"].json()["user"]["name"]
            )

        with allure.step("Проверка логина с новым паролем"):
            login_payload = {
                "email": new_user["payload"]["email"],
                "password": update_payload["password"],
            }
            with allure.step("Отправка запрса на логин"):
                response = login_user(login_payload)
            with allure.step("Проверка успешности логина"):
                assert response.json()["success"] == True

    @allure.title("Тест на апдейт name,email и password без авторизации")
    @pytest.mark.parametrize(
        "field_to_update, new_value",
        [
            ("email", generate_new_user_email),
            ("name", generate_new_user_name),
            ("password", generate_new_user_password),
        ],
        ids=["update_email", "update_name", "update_password"],
    )
    def test_update_user_name_and_email_without_authorization_false(
        self, new_user, field_to_update, new_value
    ):

        with allure.step("подготовка данных для апдейта"):
            update_payload = new_user['payload'].copy()
            update_payload[field_to_update] = new_value()

        with allure.step("Отправка запроса на апдейт"):
            response = update_user_info(update_payload)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 401

        with allure.step("Проверка тела ответа"):
            assert response.json() == ERROR_UPDATE_USER_INFO_WITHOUT_AUTHORIZATION

    
