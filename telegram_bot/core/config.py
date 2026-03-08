from envparse import Env
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_PATH = BASE_DIR / "envs" / ".env"

env = Env()

env.read_envfile(ENV_PATH)

@dataclass
class Settings():
	TG_BOT_SERVER:str = env.str("TG_BOT_SERVER")
	TG_BOT_TOKEN:str = env.str("TG_BOT_TOKEN")

	DATABASE_URL:str = env.str("DATABASE_URL")

	HOST_URL:str = env.str("HOST_URL")
	HOST_PORT:int = env.int("HOST_PORT")

settings = Settings()