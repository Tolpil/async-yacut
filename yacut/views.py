"""View-функции пользовательского интерфейса YaCut."""

import asyncio
from http import HTTPStatus

from flask import abort, redirect, render_template

from yacut import app
from yacut.forms import FilesForm, URLForm
from yacut.models import URLMap
from yacut.yadisk import upload_files


@app.route('/', methods=['GET', 'POST'])
def index_view():
    """Главная страница: форма создания короткой ссылки."""
    form = URLForm()
    if form.validate_on_submit():
        url_map = URLMap.create(
            original=form.original_link.data,
            short=form.custom_id.data or None,
        )
        return render_template(
            'index.html',
            form=form,
            short_link=url_map.to_dict()['short_link'],
        )
    return render_template('index.html', form=form)


@app.route('/files', methods=['GET', 'POST'])
def files_view():
    """Страница загрузки файлов на Яндекс.Диск."""
    form = FilesForm()
    if form.validate_on_submit():
        uploads = asyncio.run(
            upload_files(form.files.data, app.config['DISK_TOKEN'])
        )
        results = []
        for file_name, download_url in uploads:
            url_map = URLMap.create(original=download_url)
            results.append({
                'file_name': file_name,
                'short_link': url_map.to_dict()['short_link'],
            })
        return render_template('files.html', form=form, results=results)
    return render_template('files.html', form=form)


@app.route('/<string:short>', methods=['GET'])
def redirect_view(short):
    """Перенаправляет по короткой ссылке на оригинальный адрес."""
    url_map = URLMap.get_by_short(short)
    if url_map is None:
        abort(HTTPStatus.NOT_FOUND)
    return redirect(url_map.original)
