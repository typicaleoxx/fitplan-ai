# this file keeps all the important app settings in one place
# it is important because instead of hardcoding secret keys and database urls,
# we load them from the .env file and use them safely in the app

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


# this class reads values from our .env file
class Settings(BaseSettings):
    # just the app name
    app_name: str = "FitPlan AI"

    # database url comes from .env
    database_url: str = Field(alias="DATABASE_URL")

    # jwt secret key also comes from .env
    jwt_secret_key: str = Field(alias="JWT_SECRET_KEY")

    # this is the algorithm we use for jwt
    jwt_algorithm: str = Field(default="HS256", alias="JWT_ALGORITHM")

    # token expiry time in minutes
    access_token_expire_minutes: int = Field(
        default=60, alias="ACCESS_TOKEN_EXPIRE_MINUTES"
    )

    # this tells pydantic to load values from .env
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


# now we can use settings anywhere in the app
settings = Settings()
