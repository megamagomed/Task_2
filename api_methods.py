import requests

from urls import CREATE_USER_URL, LOGIN_URL, USER_INFO_URL, INGREDIENTS_URL, ORDER_URL

def register_new_user_and_return_login_password_name(payload):
    
    response = requests.post(CREATE_USER_URL, data=payload)
    return response, payload

def login_user(payload):
    return requests.post(LOGIN_URL, data=payload)

def delete_user(access_token):
    headers = {"Authorization": access_token}
    return requests.delete(USER_INFO_URL, headers=headers)

def update_user_info(payload, access_token=None):
    headers = {"Authorization": access_token}
    return requests.patch(USER_INFO_URL, data=payload, headers= headers)

def create_order(payload, access_token=None):
    headers = {"Authorization": access_token}
    return requests.post(ORDER_URL, data=payload, headers=headers)

def get_ingredients_info():
    return requests.get(INGREDIENTS_URL)

def get_user_orders_info(access_token=None):
    headers = {"Authorization": access_token}
    return requests.get(ORDER_URL, headers=headers)

