import requests
import os
from dotenv import load_dotenv

load_dotenv()

def _raise_for_status(r):
    try:
        r.raise_for_status()
    except requests.HTTPError as e:
        body = r.text.strip()
        message = f"{e} - {body}" if body else str(e)
        raise requests.HTTPError(message, response=r) from None

class RDFoxClient:

    def __init__(self):
        self.base_url = os.getenv("RDFOX_URL").rstrip("/")

        username = os.getenv("RDFOX_USERNAME", "")
        password = os.getenv("RDFOX_PASSWORD", "")

        if (not username and not password) or (username == "guest" and not password):
            self.auth = None
        else:
            self.auth = (username, password)

    def get(self, path, **kwargs):
        r = requests.get(self.base_url + path, auth=self.auth, **kwargs)
        _raise_for_status(r)
        return r.text

    def post(self, path, **kwargs):
        r = requests.post(self.base_url + path, auth=self.auth, **kwargs)
        _raise_for_status(r)
        return r.text

    def put(self, path, **kwargs):
        r = requests.put(self.base_url + path, auth=self.auth, **kwargs)
        _raise_for_status(r)
        return r.text

    def patch(self, path, **kwargs):
        r = requests.patch(self.base_url + path, auth=self.auth, **kwargs)
        _raise_for_status(r)
        return r.text

    def delete(self, path):
        response = requests.delete(self.base_url + path, auth=self.auth)
        _raise_for_status(response)

        if response.text:
            return response.text

        return {"status": "success"}