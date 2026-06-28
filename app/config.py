import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]


class Settings:
    app_name = os.getenv("APP_NAME", "Next Word Generation API")
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8001"))
    allowed_origins = [
        origin.strip()
        for origin in os.getenv(
            "ALLOWED_ORIGINS",
            "https://local.rediffmailpro.com:3000,http://localhost:3000,http://127.0.0.1:3000",
        ).split(",")
        if origin.strip()
    ]
    generator_script_path = Path(
        os.getenv("GENERATOR_SCRIPT_PATH", "Model/next_word_generator.py")
    )

    @property
    def resolved_generator_script_path(self):
        if self.generator_script_path.is_absolute():
            return self.generator_script_path
        return (BASE_DIR / self.generator_script_path).resolve()


settings = Settings()
