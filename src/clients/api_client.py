import requests
from requests.auth import HTTPBasicAuth
from src.config.settings import settings

class APIClient:
    def __init__(self, u, p):
        self.base_url = settings.BASE_URL
        self.auth = HTTPBasicAuth(u,p)

    def get(self,p): return requests.get(self.base_url+p, auth=self.auth)
    def post(self,p,json=None): return requests.post(self.base_url+p, auth=self.auth,json=json)
