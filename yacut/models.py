"""Модель данных проекта YaCut."""

from datetime import datetime
from random import choices

from flask import url_for

from yacut import db
from yacut.constants import (ALLOWED_CHARS, MAX_SHORT_ID_ATTEMPTS,
                             ORIGINAL_MAX_LENGTH, SHORT_ID_LENGTH,
                             SHORT_ID_GENERATION_ERROR_MESSAGE,
                             SHORT_MAX_LENGTH)


class URLMap(db.Model):
    """Соответствие оригинальной ссылки и короткого идентификатора."""

    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.String(ORIGINAL_MAX_LENGTH), nullable=False)
    short = db.Column(
        db.String(SHORT_MAX_LENGTH), nullable=False, unique=True, index=True
    )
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
    def get_by_short(cls, short):
        """Возвращает запись по её короткому идентификатору."""
        return cls.query.filter_by(short=short).first()

    @classmethod
    def is_short_id_taken(cls, short_id):
        """Проверяет, занят ли короткий идентификатор."""
        return cls.get_by_short(short_id) is not None

    @classmethod
    def get_unique_short_id(cls):
        """Возвращает свободный короткий идентификатор."""
        for _ in range(MAX_SHORT_ID_ATTEMPTS):
            short_id = ''.join(choices(ALLOWED_CHARS, k=SHORT_ID_LENGTH))
            if not cls.is_short_id_taken(short_id):
                return short_id
        raise RuntimeError(SHORT_ID_GENERATION_ERROR_MESSAGE)

    @classmethod
    def create(cls, original, short=None):
        """Создаёт и сохраняет новую запись в базе данных."""
        if not short:
            short = cls.get_unique_short_id()
        url_map = cls(original=original, short=short)
        db.session.add(url_map)
        db.session.commit()
        return url_map
