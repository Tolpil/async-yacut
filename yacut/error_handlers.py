"""Обработчики ошибок проекта YaCut."""

from http import HTTPStatus

from flask import jsonify, render_template, request

from yacut import app


@app.errorhandler(HTTPStatus.NOT_FOUND)
def page_not_found(error):
    """Обрабатывает ошибку 404 для интерфейса и API."""
    if request.path.startswith('/api/'):
        return jsonify(
            message='Указанный id не найден'
        ), HTTPStatus.NOT_FOUND
    return render_template('404.html'), HTTPStatus.NOT_FOUND
