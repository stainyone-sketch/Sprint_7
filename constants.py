BASE_URL = "https://qa-scooter.praktikum-services.ru"

COURIER_CREATE = "/api/v1/courier"
COURIER_LOGIN = "/api/v1/courier/login"
COURIER_DELETE = "/api/v1/courier/{}"

ORDERS_CREATE = "/api/v1/orders"
ORDERS_LIST = "/api/v1/orders"
ORDERS_TRACK = "/api/v1/orders/track"

ERROR_MISSING_DATA = "Недостаточно данных для создания учетной записи"
ERROR_LOGIN_FAILED = "Недостаточно данных для входа"
ERROR_DUPLICATE = "Этот логин уже используется"
ERROR_LOGIN_NOT_FOUND = "Учетная запись не найдена"

HTTP_OK = 200
HTTP_CREATED = 201
HTTP_BAD_REQUEST = 400
HTTP_CONFLICT = 409
ERROR_DUPLICATE_LOGIN = "Этот логин уже используется"
ERROR_MISSING_DATA = "Недостаточно данных для создания учетной записи"
ERROR_LOGIN_FAILED = "Недостаточно данных для входа"
