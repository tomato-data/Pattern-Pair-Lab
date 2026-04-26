from urllib.request import urlopen
from urllib.error import URLError, HTTPError
import json


class HttpClient:
    def __init__(self, max_retries, base_url, logger):
        self.max_retries = max_retries
        self.base_url = base_url
        self.logger = logger

    def get(self, url, mode):
        if mode == "basic":
            with urlopen(self._build_url(url)) as resp:
                return resp.status, json.loads(resp.read())
        elif mode == "retry":
            attempts = 0
            while attempts < self.max_retries:
                try:
                    with urlopen(self._build_url(url)) as resp:
                        return resp.status, json.loads(resp.read())
                except (HTTPError, URLError):
                    attempts += 1
            # FIXME: all retries failed = what should we return? (anti-pattern: undecided)
            raise Exception("retry failed")
        else:
            raise ValueError(...)

    def _build_url(self, url):
        return self.base_url + url
