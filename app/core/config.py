import os
from typing import Union, List

from pydantic import ConfigDict
from pydantic_settings import BaseSettings 
from dotenv import load_dotenv, find_dotenv

from app.core.logger import log_event

load_dotenv(find_dotenv())

ENVIRONMENT = os.getenv("ENVIRONMENT", 'dev').lower()
match ENVIRONMENT:
    case 'test':
        log_event("Server", "Loading test environment variables..."    )
        load_dotenv(dotenv_path=".env.test", override=True)
    case 'prod':
        log_event("Server", "Loading production environment variables...")
        load_dotenv(dotenv_path=".env", override=True)
    case 'dev' | _:
        log_event("Server", "Loading development environment variables...")
        load_dotenv(dotenv_path=".env.dev", override=True)

DATABASE_USERNAME = os.getenv('DATABASE_USERNAME')
DATABASE_PASSWORD = os.getenv('DATABASE_PASSWORD')
DATABASE_HOST = os.getenv('DATABASE_HOST')
DATABASE_PORT = os.getenv('DATABASE_PORT')
DATABASE_NAME = os.getenv('DATABASE_NAME')
BACKEND_CORS_ORIGINS = os.getenv('BACKEND_CORS_ORIGINS', '*')
SERVER_CHANNEL = os.getenv('SERVER_CHANNEL', 'WEB')
JWT_ALG = os.getenv("JWT_ALG", "HS256")
CURRENT_KID = os.getenv("CURRENT_KID", "v1")
JWT_SECRETS = os.getenv("JWT_SECRETS", "change-me").split(",")
ACCESS_TTL = os.getenv("ACCESS_TTL", 600)
PASSWORD_PEPPER = os.getenv("PASSWORD_PEPPER", "PBW5")

class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env")

    PROJECT_NAME: str = "FiscalDocs API"
    PROJECT_DESCRIPTION: str = "Virtual fitting room backend for fake fashion dreams"
    BACKEND_CORS_ORIGINS: Union[List[str], str] = [origin.strip() for origin in BACKEND_CORS_ORIGINS.split(",")]

    DATABASE_URL: str = f"postgresql+psycopg2://{DATABASE_USERNAME}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ALGORITHM: str = "HS256"
    SERVER_CHANNEL: str = SERVER_CHANNEL
    JWT_ALG: str = JWT_ALG
    CURRENT_KID: str = CURRENT_KID
    KEYSET: dict[str,str] = {f"v{i+1}": secret for i, secret in enumerate(JWT_SECRETS)}
    ACCESS_TTL: int = ACCESS_TTL
    PASSWORD_PEPPER: str = PASSWORD_PEPPER

settings = Settings()