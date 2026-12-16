"""Формы проекта YaCut."""

from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, MultipleFileField
from wtforms import StringField, SubmitField
from wtforms.validators import (DataRequired, Length, Optional, Regexp, URL,
                                ValidationError)

from yacut.constants import (CUSTOM_ID_REGEX, FIELD_REQUIRED_MESSAGE,
                             FILE_REQUIRED_MESSAGE, INVALID_SHORT_ID_MESSAGE,
                             INVALID_URL_MESSAGE, MAX_CUSTOM_ID_LENGTH,
                             RESERVED_SHORT_ID, SHORT_ID_EXISTS_MESSAGE)
from yacut.models import URLMap


class URLForm(FlaskForm):
    """Форма создания короткой ссылки на главной странице."""

    original_link = StringField(
        'Длинная ссылка',
        validators=[
            DataRequired(message=FIELD_REQUIRED_MESSAGE),
            URL(message=INVALID_URL_MESSAGE),
        ],
    )
    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Optional(),
            Length(
                max=MAX_CUSTOM_ID_LENGTH,
                message=INVALID_SHORT_ID_MESSAGE,
            ),
            Regexp(
                CUSTOM_ID_REGEX,
                message=INVALID_SHORT_ID_MESSAGE,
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
            raise ValidationError(SHORT_ID_EXISTS_MESSAGE)


class FilesForm(FlaskForm):
    """Форма загрузки файлов на странице /files."""

    files = MultipleFileField(
        'Выберите файлы',
        validators=[FileRequired(message=FILE_REQUIRED_MESSAGE)],
    )
    submit = SubmitField('Загрузить')
