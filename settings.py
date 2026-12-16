"""Настройки Oracle и Ollama."""

from dataclasses import dataclass


DEFAULT_FORMAT_RETRIES = 2


@dataclass(frozen=True)
class Settings:
    oracle_user: str
    oracle_password: str
    oracle_dsn: str
    column_id: int
    ollama_url: str
    ollama_model: str
    ollama_api_key: str
    ollama_format_retries: int


def load_settings():
    try:
        import config
    except ModuleNotFoundError as exc:
        if exc.name != "config":
            raise
        raise ValueError("Переименуйте config-example.py в config.py и заполните его.") from None
    except SyntaxError as exc:
        raise ValueError(f"Синтаксическая ошибка в config.py, строка {exc.lineno}.") from None

    for key in ("ORACLE_USER", "ORACLE_PASSWORD", "ORACLE_DSN"):
        value = getattr(config, key, None)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Заполните {key} в файле config.py.")

    column_id = getattr(config, "COLUMN_ID", None)
    if type(column_id) is not int:
        raise ValueError("Укажите целое число в COLUMN_ID в файле config.py.")

    retries = getattr(config, "OLLAMA_FORMAT_RETRIES", None)
    if retries is None:
        retries = DEFAULT_FORMAT_RETRIES
    if type(retries) is not int or retries < 0:
        raise ValueError("Укажите неотрицательное целое число в OLLAMA_FORMAT_RETRIES.")

    return Settings(
        oracle_user=config.ORACLE_USER,
        oracle_password=config.ORACLE_PASSWORD,
        oracle_dsn=config.ORACLE_DSN,
        column_id=column_id,
        ollama_url=getattr(config, "OLLAMA_URL", "") or "http://127.0.0.1:11434/v1",
        ollama_model=getattr(config, "OLLAMA_MODEL", "") or "qwen2.5:7b",
        ollama_api_key=getattr(config, "OLLAMA_API_KEY", "") or "ollama",
        ollama_format_retries=retries,
    )

