"""Обработчики ошибок проекта YaCut."""

from http import HTTPStatus

from flask import jsonify, render_template, request

from yacut import app
from yacut.constants import API_URL_PREFIX, SHORT_ID_NOT_FOUND_MESSAGE


@app.errorhandler(HTTPStatus.NOT_FOUND)
def page_not_found(error):
    """Обрабатывает ошибку 404 для интерфейса и API."""
    if request.path.startswith(API_URL_PREFIX):
        return (
            jsonify(message=SHORT_ID_NOT_FOUND_MESSAGE),
            HTTPStatus.NOT_FOUND,
        )
    return render_template('404.html'), HTTPStatus.NOT_FOUND
