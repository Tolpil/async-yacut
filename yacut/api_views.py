"""API проекта YaCut."""

import re
from http import HTTPStatus

from flask import jsonify, request

from yacut import app
from yacut.constants import (ALLOWED_CHARS, MAX_CUSTOM_ID_LENGTH,
                             RESERVED_SHORT_ID)
from yacut.models import URLMap


CUSTOM_ID_PATTERN = re.compile(
    r'^[' + ALLOWED_CHARS + r']{1,' + str(MAX_CUSTOM_ID_LENGTH) + r'}$'
)


def is_valid_custom_id(custom_id):
    """Проверяет, что короткий идентификатор допустим."""
    return bool(CUSTOM_ID_PATTERN.fullmatch(custom_id))


@app.route('/api/id/', methods=['POST'])
def create_short_link():
    """Создаёт новую короткую ссылку."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(
            message='Отсутствует тело запроса'
        ), HTTPStatus.BAD_REQUEST

    if not data.get('url'):
        return jsonify(
            message='"url" является обязательным полем!'
        ), HTTPStatus.BAD_REQUEST

    custom_id = data.get('custom_id')
    if custom_id:
        if not isinstance(custom_id, str) or not is_valid_custom_id(custom_id):
            return jsonify(
                message='Указано недопустимое имя для короткой ссылки'
            ), HTTPStatus.BAD_REQUEST
        if (custom_id == RESERVED_SHORT_ID
                or URLMap.is_short_id_taken(custom_id)):
            return jsonify(
                message='Предложенный вариант короткой ссылки уже существует.'
            ), HTTPStatus.BAD_REQUEST

    url_map = URLMap.create(original=data['url'], short=custom_id)
    return jsonify(url_map.to_dict()), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/', methods=['GET'])
def get_original_link(short_id):
    """Возвращает оригинальную ссылку по короткому идентификатору."""
    url_map = URLMap.query.filter_by(short=short_id).first()
    if url_map is None:
        return jsonify(
            message='Указанный id не найден'
        ), HTTPStatus.NOT_FOUND
    return jsonify(url=url_map.original), HTTPStatus.OK
