from pydantic import EmailStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_ignore_empty=True,
        extra="ignore"
    )
    
    
    

    EMAIL: EmailStr
    FULLNAME: str
    STACK: str


settings = Settings()

print(settings.FULLNAME)
print(settings.EMAIL)
print("Hi Aliyu")

