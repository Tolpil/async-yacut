"""Общие константы проекта YaCut."""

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

# Идентификатор, зарезервированный под страницу загрузки файлов.
RESERVED_SHORT_ID = 'files'

# Значения по умолчанию для конфигурации приложения.
# Они валидны и позволяют запускать проект и проходить тесты без файла .env.
DEFAULT_SECRET_KEY = 'SUP3R-S3CR3T-K3Y-F0R-MY-PR0J3CT'
DEFAULT_DATABASE_URI = 'sqlite:///db.sqlite3'
DEFAULT_DISK_TOKEN = 'y0_AgAAAAAB1234567890'
