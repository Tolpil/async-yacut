"""Формы проекта YaCut."""

from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, MultipleFileField
from wtforms import StringField, SubmitField
from wtforms.validators import (DataRequired, Length, Optional, Regexp, URL,
                                ValidationError)

from yacut.constants import (ALLOWED_CHARS, MAX_CUSTOM_ID_LENGTH,
                             RESERVED_SHORT_ID)
from yacut.models import URLMap


class URLForm(FlaskForm):
    """Форма создания короткой ссылки на главной странице."""

    original_link = StringField(
        'Длинная ссылка',
        validators=[
            DataRequired(message='Обязательное поле.'),
            URL(message='Некорректная ссылка.'),
        ],
    )
    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Optional(),
            Length(
                max=MAX_CUSTOM_ID_LENGTH,
                message='Указано недопустимое имя для короткой ссылки',
            ),
            Regexp(
                rf'^[{ALLOWED_CHARS}]+$',
                message='Указано недопустимое имя для короткой ссылки',
            ),
        ],
    )
    submit = SubmitField('Создать')

    def validate_custom_id(self, field):
        """Проверяет, свободен ли предложенный короткий идентификатор."""
        if field.data and (
            field.data == RESERVED_SHORT_ID
            or URLMap.is_short_id_taken(field.data)
        ):
            raise ValidationError(
                'Предложенный вариант короткой ссылки уже существует.'
            )


class FilesForm(FlaskForm):
    """Форма загрузки файлов на странице /files."""

    files = MultipleFileField(
        'Выберите файлы',
        validators=[FileRequired(message='Выберите хотя бы один файл.')],
    )
    submit = SubmitField('Загрузить')
