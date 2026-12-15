"""Модель данных проекта YaCut."""

from datetime import datetime
from random import choices

from flask import url_for

from yacut import db
from yacut.constants import ALLOWED_CHARS, SHORT_ID_LENGTH


def get_unique_short_id():
    """Возвращает свободный короткий идентификатор."""
    while True:
        short_id = ''.join(choices(ALLOWED_CHARS, k=SHORT_ID_LENGTH))
        if not URLMap.query.filter_by(short=short_id).first():
            return short_id


class URLMap(db.Model):
    """Соответствие оригинальной ссылки и короткого идентификатора."""

    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.String(2048), nullable=False)
    short = db.Column(db.String(16), nullable=False, unique=True, index=True)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)

    def to_dict(self):
        """Возвращает запись в виде словаря со ссылками."""
        return dict(
            url=self.original,
            short_link=url_for(
                'redirect_view', short=self.short, _external=True
            ),
        )

    @classmethod
    def is_short_id_taken(cls, short_id):
        """Проверяет, занят ли короткий идентификатор."""
        return cls.query.filter_by(short=short_id).first() is not None

    @classmethod
    def create(cls, original, short=None):
        """Создаёт и сохраняет новую запись в базе данных."""
        if not short:
            short = get_unique_short_id()
        url_map = cls(original=original, short=short)
        db.session.add(url_map)
        db.session.commit()
        return url_map
