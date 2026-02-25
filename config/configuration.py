import os

class TestConfig:

    ENV = os.getenv("TEST_ENV", "QA")

    if ENV == "QA":
        BASE_URL = "https://jsonplaceholder.typicode.com/posts/1"
    elif ENV == "DEV":
        BASE_URL = "https://dev.example.com/api"
    else:
        BASE_URL = "https://example.com"

    TIMEOUT = 30
