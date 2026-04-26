import allure

from api_methods import login_user
from helpers import generate_new_user_email, generate_new_user_password
from data import ERROR_LOGIN_WRONG_PASS_OR_EMAIL


class TestLoginUser:

    @allure.title("Тест успешный логин")
    def test_login_existing_user_success(self, new_user):
        with allure.step("Подготовка данных для логина"):
            login_payload = {
                "email": new_user["payload"]["email"],
                "password": new_user["payload"]["password"],
            }
            with allure.step("Отправка запрса на логин"):
                response = login_user(login_payload)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 200

        with allure.step("Проверка тела ответа"):
            assert response.json()["success"] == True
            assert "accessToken" in response.json(), "В ответе нет accessToken"
            assert "refreshToken" in response.json(), "В ответе нет refreshToken"
            assert (
                response.json()["user"]["email"]
                == new_user["response"].json()["user"]["email"]
            )
            assert (
                response.json()["user"]["name"]
                == new_user["response"].json()["user"]["name"]
            )

    @allure.title("Тест логина с неверным логином и паролем")
    def test_login_wrong_login_and_password_fail(self, new_user):
        with allure.step("Подготовка неверных данных для логина"):
            login_payload = {
                "email": generate_new_user_email(),
                "password": generate_new_user_password(),
            }

        with allure.step("Отправка запрса на логин"):
            response = login_user(login_payload)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 401

        with allure.step("Проверка тела ответа"):
            assert response.json()["success"] == False
            assert response.json() == ERROR_LOGIN_WRONG_PASS_OR_EMAIL
