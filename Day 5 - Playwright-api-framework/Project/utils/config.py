"""Environment and API configuration (Lab 9, Lab 15)."""

import os

BASE_URL = "https://jsonplaceholder.typicode.com"
API_TOKEN = os.getenv("API_TOKEN", "dummy-token")
