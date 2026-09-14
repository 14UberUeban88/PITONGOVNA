import json
from datetime import datetime

def save_to_json(weather_data):
    """
    Сохраняет информацию о погоде в файл weather_history.json.
    Добавляет временную метку, дописывает данные или создает файл с нуля.
    """
    file_name = "weather_history.json"
    
    # 1. Добавляем к данным текущую дату и время
    weather_data['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 2. Пытаемся прочитать существующую историю
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            history = json.load(file)
            # Проверяем, что в файле действительно список, а не другой тип данных
            if not isinstance(history, list):
                history = []
    except (FileNotFoundError, json.JSONDecodeError):
        # Если файл не существует ИЛИ поврежден — начинаем новую историю
        history = []
    
    # 3. Дописываем новую запись в список истории
    history.append(weather_data)
    
    # 4. Сохраняем обновленный список обратно в JSON
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=4)
    print(f"Данные успешно сохранены в {file_name}")

# ПРИМЕР ИСПОЛЬЗОВАНИЯ
# Допустим, ваш сервис погоды вернул такой словарь:
current_weather = {
    "city": "Москва",
    "temperature": 18,
    "description": "Переменная облачность"
}

# Вызываем метод для сохранения
save_to_json(current_weather)
