import os

class Settings:
    BASE_URL = os.getenv("BASE_URL", "http://localhost:8080")
    USERS = {"test1":"test123","test2":"test456"}

settings = Settings()
