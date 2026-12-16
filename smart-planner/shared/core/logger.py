import logging
import os
from dotenv import load_dotenv

load_dotenv()

#로그레벨 정하기. debug가 아니면 info레벨
log_mode = os.getenv("LOGGING_MODE", "info").lower()
log_level = logging.DEBUG if log_mode == "debug" else logging.INFO

#포맷은 시간,로그레벨, 로거이름, 파일과 줄 번호, 메세지 순
LOG_FORMAT = "%(asctime)s [%(levelname)s] %(name)s (%(filename)s:%(lineno)d) - %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

#전체 로깅 설정 적용
logging.basicConfig(
    level=log_level,
    format=LOG_FORMAT,
    datefmt=DATE_FORMAT,
    force=True, #기존 설정 있어도 덮어씀
)

def get_logger(name: str | None = None) -> logging.Logger:
    logger_name = name or os.getenv("LOGGER_NAME", "planner-api")
    return logging.getLogger(logger_name)

logger = get_logger()