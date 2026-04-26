import uuid
import random

from faker import Faker
from api_methods import get_ingredients_info

def generate_new_user_name():
    fake = Faker()
    new_user_name = fake.user_name()
    return new_user_name

def generate_new_user_password():
    fake = Faker()
    new_user_password = fake.password()
    return new_user_password

def generate_new_user_email():
    fake = Faker()
    new_user_email = f"test_email{uuid.uuid4()}@example.com"
    return new_user_email

def choose_ingredients_for_order():
    ingredients_response = get_ingredients_info().json()
    all_ingredients_map = {}
    for item in ingredients_response["data"]:
        all_ingredients_map[item['_id']] = item['name']
    
    count = random.randint(1,3)
    random_ingredients_for_order = random.sample(list(all_ingredients_map.keys()), count)
    return random_ingredients_for_order

def generate_wrong_ingredient_id():
    wrong_ingredient_id = uuid.uuid4()
    return str(wrong_ingredient_id)
