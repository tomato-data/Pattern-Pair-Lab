from dataclasses import dataclass
from typing import Protocol


@dataclass
class Response:
    status: int
    body: dict


class Transport(Protocol):
    """실제 HTTP 호출 Seam (Ep.2 DI)"""

    def send(self, url: str, headers: dict) -> Response: ...


class FakeTransport:
    """테스트용 — Stub + Spy 혼합"""

    def __init__(self, responses: list[Response]):
        self.responses = list(responses)
        self.calls: list[tuple[str, dict]] = []

    def send(self, url: str, headers: dict) -> Response:
        self.calls.append((url, dict(headers)))
        return self.responses.pop(0)


class HttpClient(Protocol):
    def get(self, url: str) -> Response: ...


class BasicHttpStrategy:
    def __init__(self, transport: Transport):
        self._transport = transport

    def get(self, url: str) -> Response:
        return self._transport.send(url, {})


class RetryableHttpStrategy:
    def __init__(self, transport: Transport, max_retries: int):
        self._transport = transport
        self._max_retries = max_retries

    def get(self, url: str) -> Response:
        response = self._transport.send(url, {})
        for _ in range(self._max_retries - 1):
            if response.status < 500:
                return response
            response = self._transport.send(url, {})
        return response
