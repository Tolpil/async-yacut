"""View-функции пользовательского интерфейса YaCut."""

from flask import abort, redirect, render_template

from yacut import app
from yacut.forms import URLForm
from yacut.models import URLMap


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


@app.route('/<string:short>', methods=['GET'])
def redirect_view(short):
    """Перенаправляет по короткой ссылке на оригинальный адрес."""
    url_map = URLMap.query.filter_by(short=short).first()
    if url_map is None:
        abort(404)
    return redirect(url_map.original)
