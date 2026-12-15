"""Инициализация Flask-приложения YaCut."""

import os

from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from yacut.constants import (DEFAULT_DATABASE_URI, DEFAULT_DISK_TOKEN,
                             DEFAULT_SECRET_KEY)

app = Flask(__name__)

# Значения ключей конфигурации берутся из переменных окружения.
# Для каждой переменной задано валидное значение по умолчанию,
# чтобы приложение работало и без файла .env.
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', DEFAULT_SECRET_KEY)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URI', DEFAULT_DATABASE_URI
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['DISK_TOKEN'] = os.getenv('DISK_TOKEN', DEFAULT_DISK_TOKEN)

db = SQLAlchemy(app)
migrate = Migrate(app, db)

from yacut import models  # noqa: E402,F401
from yacut import views  # noqa: E402,F401
from yacut import api_views  # noqa: E402,F401
from yacut import error_handlers  # noqa: E402,F401
