"""Асинхронная работа с API Яндекс.Диска."""

import aiohttp

DISK_API_URL = 'https://cloud-api.yandex.net/v1/disk/resources'


async def get_upload_link(session, headers, path):
    """Запрашивает ссылку для загрузки файла."""
    async with session.get(
        f'{DISK_API_URL}/upload', params={'path': path}, headers=headers
    ) as response:
        response.raise_for_status()
        return (await response.json())['href']


async def upload_file(session, headers, upload_url, file_data):
    """Загружает файл по полученной ссылке."""
    async with session.put(upload_url, data=file_data) as response:
        response.raise_for_status()


async def get_download_link(session, headers, path):
    """Запрашивает ссылку для скачивания файла."""
    async with session.get(
        f'{DISK_API_URL}/download', params={'path': path}, headers=headers
    ) as response:
        response.raise_for_status()
        return (await response.json())['href']


async def upload_files(files, token):
    """Загружает файлы на Яндекс.Диск и возвращает ссылки на скачивание."""
    headers = {'Authorization': f'OAuth {token}'}
    results = []
    async with aiohttp.ClientSession() as session:
        for file in files:
            path = 'disk:/' + file.filename
            upload_url = await get_upload_link(session, headers, path)
            await upload_file(session, headers, upload_url, file.read())
            download_url = await get_download_link(session, headers, path)
            results.append((file.filename, download_url))
    return results
