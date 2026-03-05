"""
Конфигурация приложения
"""
import logging
import sys
from pydantic_settings import BaseSettings, SettingsConfigDict

# === Настройка логирования ===
def setup_logging():
    """Настройка логирования для всего приложения"""
    log_format = "%(asctime)s | %(levelname)-8s | %(name)-25s | %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"
    
    # Основной логгер
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        datefmt=date_format,
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    # Уменьшаем логи от сторонних библиотек
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
    logging.getLogger("openai").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("selenium").setLevel(logging.WARNING)
    logging.getLogger("WDM").setLevel(logging.WARNING)
    
    return logging.getLogger("competitor_monitor")

# Инициализация логгера
logger = setup_logging()


class Settings(BaseSettings):
    """Настройки приложения"""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
    # ProxyAPI (OpenAI-совместимый)
    proxy_api_key: str = ""
    proxy_api_base_url: str = "https://api.proxyapi.ru/openai/v1"
    openai_model: str = "gpt-4o-mini"
    openai_vision_model: str = "gpt-4o-mini"
    
    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    # История
    history_file: str = "history.json"
    max_history_items: int = 10
    
    # URL конкурентов для автоматического парсинга
    competitor_urls: list[str] = [
        "https://leads-solver.ru",
        "https://zvonki-i-prodazhi.ru",
        "https://marketing.salesworld.pro",
        "https://lead4you.ru",
        "https://toptalkers.ru",
        "https://victoryagency.ru",
    ]
    
    # Парсер
    parser_timeout: int = 10
    parser_user_agent: str = (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    )
    
    # Лимит загрузки файлов (байт): 10 МБ
    max_upload_size: int = 10 * 1024 * 1024


settings = Settings()

