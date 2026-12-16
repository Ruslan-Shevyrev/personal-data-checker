# Проверка колонки Oracle на персональные данные

Python-программа читает выбранную колонку из `APP_PDATA.DBCOLUMNS`, собирает связанные значения `APP_PDATA.DBRECORDS.VAL` в массив и передаёт JSON в локальную модель Ollama через LangChain. Перед каждым вызовом модели программа перечитывает справочник `APP_PDATA.CHECKS`. Пользователю Oracle нужен доступ на чтение трёх таблиц.

## Запуск в PowerShell

Установите Python 3.10+ и запустите Ollama. В [settings.py](settings.py) задайте `COLUMN_ID`. Там же можно изменить модель и адрес Ollama.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ollama pull qwen2.5:7b

$env:ORACLE_USER = 'your_user'
$env:ORACLE_PASSWORD = Read-Host -MaskInput 'Пароль Oracle'
$env:ORACLE_DSN = 'db-host:1521/service_name'

.\.venv\Scripts\python.exe main.py
```

По умолчанию LangChain обращается к локальному OpenAI-совместимому API Ollama по адресу `http://127.0.0.1:11434/v1`. Локальному серверу токен не нужен. Если ваш сервер требует токен, задайте его адрес, имя модели и токен перед запуском:

```powershell
$env:OLLAMA_URL = 'https://your-server.example/v1'
$env:OLLAMA_MODEL = 'qwen2.5:7b'
$env:OLLAMA_API_KEY = Read-Host -MaskInput 'Токен Ollama'
```

Сервер должен поддерживать `response_format` типа `json_schema` в Chat Completions.

Если ответ модели не проходит проверку, программа повторяет запрос до двух раз и перед каждой попыткой заново читает справочник `CHECKS`. Число повторов можно изменить через `OLLAMA_FORMAT_RETRIES` в [settings.py](settings.py). Значение `0` отключает повторы формата.

В stdout выводится один объект JSON. Например, если справочник содержит тип ФИО с идентификатором 12:

```json
{"CLASS_CHECK":12,"description":"Формат значений соответствует фамилии с инициалами."}
```

Если подходящий тип не найден:

```json
{"CLASS_CHECK":0,"description":""}
```

Ошибки выводятся в stderr, процесс завершается с кодом 1. Модель получает все связанные значения `VAL` одним запросом. Для больших колонок проверьте, что JSON помещается в контекст модели на сервере. Просьба уложить объяснение в 100 токенов передаётся модели в промпте.

