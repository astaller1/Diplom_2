import string
import random

def generate_random_string(length: int = 10):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def generate_user_data():
    user_data = {
        'email': f'test_{generate_random_string(8)}@yandex.ru',
        'password': f'{generate_random_string()}',
        'name': f'{generate_random_string(6)}'
    }
    return user_data
 