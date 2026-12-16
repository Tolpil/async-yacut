"""Общие константы и настройки проекта YaCut."""

import re

# Символы, допустимые в коротком идентификаторе ссылки.
ALLOWED_CHARS = (
    'abcdefghijklmnopqrstuvwxyz'
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    '0123456789'
)

# Максимальная длина пользовательского короткого идентификатора.
MAX_CUSTOM_ID_LENGTH = 16

# Длина автоматически генерируемого короткого идентификатора.
SHORT_ID_LENGTH = 6

# Максимальное число попыток сгенерировать свободный идентификатор.
MAX_SHORT_ID_ATTEMPTS = 10

# Идентификатор, зарезервированный под страницу загрузки файлов.
RESERVED_SHORT_ID = 'files'

# Длины полей модели URLMap.
ORIGINAL_MAX_LENGTH = 2048
SHORT_MAX_LENGTH = 16

# Регулярные выражения для проверки короткого идентификатора.
CUSTOM_ID_REGEX = r'^[' + ALLOWED_CHARS + r']+$'
CUSTOM_ID_PATTERN = re.compile(
    r'^[' + ALLOWED_CHARS + r']{1,' + str(MAX_CUSTOM_ID_LENGTH) + r'}$'
)

# Префикс путей API.
API_URL_PREFIX = '/api/'

# Сообщения об ошибках API.
EMPTY_BODY_MESSAGE = 'Отсутствует тело запроса'
URL_REQUIRED_MESSAGE = '"url" является обязательным полем!'
INVALID_SHORT_ID_MESSAGE = 'Указано недопустимое имя для короткой ссылки'
SHORT_ID_EXISTS_MESSAGE = (
    'Предложенный вариант короткой ссылки уже существует.'
)
SHORT_ID_NOT_FOUND_MESSAGE = 'Указанный id не найден'
SHORT_ID_GENERATION_ERROR_MESSAGE = (
    'Не удалось сгенерировать свободный короткий идентификатор.'
)

# Сообщения валидации форм.
FIELD_REQUIRED_MESSAGE = 'Обязательное поле.'
INVALID_URL_MESSAGE = 'Некорректная ссылка.'
FILE_REQUIRED_MESSAGE = 'Выберите хотя бы один файл.'

# Настройки API Яндекс.Диска.
DISK_API_URL = 'https://cloud-api.yandex.net/v1/disk/resources'
DISK_FOLDER = 'app:/'

# Значения по умолчанию для конфигурации приложения.
# Они валидны и позволяют запускать проект и проходить тесты без файла .env.
DEFAULT_SECRET_KEY = 'SUP3R-S3CR3T-K3Y-F0R-MY-PR0J3CT'
DEFAULT_DATABASE_URI = 'sqlite:///db.sqlite3'
DEFAULT_DISK_TOKEN = 'y0_AgAAAAAB1234567890'
