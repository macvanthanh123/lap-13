from app.logging_config import configure_logging, get_logger

configure_logging()

logger = get_logger()

logger.info(
    "User login",
    payload={
        "email": "abc@gmail.com",
        "phone": "0901234567",
        "cccd": "001234567890",
        "passport": "C1234567",
    }
)