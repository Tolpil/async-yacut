"""API проекта YaCut."""

from http import HTTPStatus

from flask import jsonify, request

from yacut import app
from yacut.constants import (CUSTOM_ID_PATTERN, EMPTY_BODY_MESSAGE,
                             INVALID_SHORT_ID_MESSAGE, RESERVED_SHORT_ID,
                             SHORT_ID_EXISTS_MESSAGE,
                             SHORT_ID_NOT_FOUND_MESSAGE, URL_REQUIRED_MESSAGE)
from yacut.models import URLMap


@app.route('/api/id/', methods=['POST'])
def create_short_link():
    """Создаёт новую короткую ссылку."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return (
            jsonify(message=EMPTY_BODY_MESSAGE),
            HTTPStatus.BAD_REQUEST,
        )

    if not data.get('url'):
        return (
            jsonify(message=URL_REQUIRED_MESSAGE),
            HTTPStatus.BAD_REQUEST,
        )

    custom_id = data.get('custom_id')
    if custom_id and not (
        isinstance(custom_id, str)
        and CUSTOM_ID_PATTERN.fullmatch(custom_id)
    ):
        return (
            jsonify(message=INVALID_SHORT_ID_MESSAGE),
            HTTPStatus.BAD_REQUEST,
        )

    if custom_id and (
        custom_id == RESERVED_SHORT_ID
        or URLMap.is_short_id_taken(custom_id)
    ):
        return (
            jsonify(message=SHORT_ID_EXISTS_MESSAGE),
            HTTPStatus.BAD_REQUEST,
        )

    url_map = URLMap.create(original=data['url'], short=custom_id)
    return jsonify(url_map.to_dict()), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/', methods=['GET'])
def get_original_link(short_id):
    """Возвращает оригинальную ссылку по короткому идентификатору."""
    url_map = URLMap.get_by_short(short_id)
    if url_map is None:
        return (
            jsonify(message=SHORT_ID_NOT_FOUND_MESSAGE),
            HTTPStatus.NOT_FOUND,
        )
    return jsonify(url=url_map.original), HTTPStatus.OK
