import requests

class APIClient:

    def __init__(self, base_url):
        self.base_url = base_url

    def get(self):
        return requests.get(self.base_url)
