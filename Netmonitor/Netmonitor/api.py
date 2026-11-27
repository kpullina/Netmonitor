
import requests

from models import CellData, Geolocation
from database import save_cell


# Оригинальный API Netmonitor
API_URL = "https://api.netmonitor.ing/v1/searchByParameters"


def search_cell(cell: CellData):

    # 1. Проверяем входные данные
    if not cell.is_valid():
        raise ValueError("Некорректные параметры соты")

    # 3. Формируем параметры запроса

    params = {
        "mcc": str(cell.mcc),
        "mnc": str(cell.mnc),
        "lac": str(cell.lac),
        "cid": str(cell.cid),
        "radio_type": cell.radio_type.lower()
    }

    # 4. Отправляем GET-запрос оригинальному серверу
    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=20
        )

    except requests.Timeout:
        raise ValueError("Превышено время ожидания ответа сервера")

    except requests.ConnectionError:
        raise ValueError("Не удалось подключиться к серверу Netmonitor")

    except requests.RequestException as error:
        raise ValueError(f"Ошибка сетевого запроса: {error}")

    # 5. Проверяем HTTP-ответ
    if not response.ok:
        raise ValueError(
            f"Сервер Netmonitor вернул HTTP {response.status_code}: "
            f"{response.text[:300]}"
        )

    # 6. Получаем JSON
    try:
        data = response.json()

    except ValueError:
        raise ValueError("Сервер вернул некорректный JSON")

    if not isinstance(data, dict):
        raise ValueError("Неожиданный формат ответа сервера")

    # 7. Извлекаем координаты
    try:
        location = Geolocation(
            latitude=float(data["latitude"]),
            longitude=float(data["longitude"]),
            accuracy=int(data["accuracy"])
        )

    except (KeyError, TypeError, ValueError):
        raise ValueError(
            "Ответ сервера не содержит корректных координат"
        )

    # 8. Проверяем полученные координаты
    if not location.is_valid():
        raise ValueError("Получены некорректные координаты")

    # 9. Сохраняем результат в SQLite
    save_cell(cell, location)

    return location, "API Netmonitor"
