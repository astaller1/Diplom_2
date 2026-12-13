
class Urls:
    MAIN = f'https://stellarburgers.education-services.ru'
    LOGIN = f'{MAIN}/api/auth/login'
    REG = f'{MAIN}/api/auth/register'
    USER = f'{MAIN}/api/auth/user'
    INGREDIENTS = f'{MAIN}/api/ingredients'
    ORDER = f'{MAIN}/api/orders'


class ErrorMessages:
    USER_EXISTS = 'User already exists'
    REQUIRED_FIELDS = 'Email, password and name are required fields'
    INCORRECT_FIELDS = 'email or password are incorrect'
    NO_INGREDIENTS = 'Ingredient ids must be provided'

class DataHash:
    INVALID_ING_HASH = '6ae327a87e8698001b542b38_inv'
 