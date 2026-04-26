import pytest

from helpers import (
    generate_new_user_email,
    generate_new_user_name,
    generate_new_user_password,
)
from api_methods import register_new_user_and_return_login_password_name, delete_user


@pytest.fixture
def user_registration_data():
    payload = {
        "email": generate_new_user_email(),
        "password": generate_new_user_password(),
        "name": generate_new_user_name(),
    }

    yield payload


@pytest.fixture
def new_user(user_registration_data):

    response, payload = register_new_user_and_return_login_password_name(
        user_registration_data
    )
    user_data = {"response": response, "payload": payload}
    yield user_data
    if response.json()["success"] == True:
        delete_user(response.json()["accessToken"])
        
