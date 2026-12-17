# Проверка колонки Oracle на персональные данные

Python-программа читает выбранную колонку из `APP_PDATA.DBCOLUMNS`, собирает связанные значения `APP_PDATA.DBRECORDS.VAL` в массив и передаёт JSON в локальную модель Ollama через LangChain. Перед каждым вызовом модели программа перечитывает справочник `APP_PDATA.CHECKS`. Пользователю Oracle нужен доступ на чтение трёх таблиц.

## Запуск в PowerShell

Установите Python 3.10+ и запустите Ollama. Переименуйте [config-example.py](config-example.py) в `config.py` и заполните `ORACLE_USER`, `ORACLE_PASSWORD`, `ORACLE_DSN` и `COLUMN_ID`. Укажите `COLUMN_ID` целым числом.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ollama pull qwen2.5:7b

.\.venv\Scripts\python.exe main.py
```

Шаблон читает параметры Oracle и Ollama из одноимённых переменных окружения. Для Ollama заданы локальный адрес `http://127.0.0.1:11434/v1` и модель `qwen2.5:7b` по умолчанию. Если сервер требует токен, задайте `OLLAMA_API_KEY`.

Сервер должен поддерживать `response_format` типа `json_schema` в Chat Completions.

Если ответ модели не проходит проверку, программа повторяет запрос до двух раз и перед каждой попыткой заново читает справочник `CHECKS`. Число повторов задаётся через `OLLAMA_FORMAT_RETRIES`. Значение `0` отключает повторы формата.

В stdout выводится один объект JSON. Например, если справочник содержит тип ФИО с идентификатором 12:

```json
{"CLASS_CHECK":12,"description":"Формат значений соответствует фамилии с инициалами."}
```

Если подходящий тип не найден:

```json
{"CLASS_CHECK":0,"description":""}
```

Ошибки выводятся в stderr, процесс завершается с кодом 1. Модель получает все связанные значения `VAL` одним запросом. Для больших колонок проверьте, что JSON помещается в контекст модели на сервере. Просьба уложить объяснение в 100 токенов передаётся модели в промпте.

## Author

<a href="https://github.com/Ruslan-Shevyrev">
	<img src="https://github.com/Ruslan-Shevyrev/ruslan-shevyrev/blob/main/logo/ruslan-shevyrev-logo-signature-transparent.svg" width="260" alt="Ruslan Shevyrev on GitHub">
</a>