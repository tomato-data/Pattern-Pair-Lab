import pytest
from unittest.mock import patch, MagicMock
from urllib.error import HTTPError, URLError
from src import HttpClient


def test_make_httpclient():
    base_url = "https://httpbin.org"
    client = HttpClient(max_retries=5, base_url=base_url, logger=None)
    status, body = client.get("/get", mode="basic")

    assert status == 200


def test_retry_eventually_succeeds():
    base_url = "https://httpbin.org"
    client = HttpClient(max_retries=3, base_url=base_url, logger=None)
    # 1) 성공 응답을 흉내 낼 mock context manager 만들기
    mock_response = MagicMock()
    mock_response.status = 200
    mock_response.read.return_value = b'{"ok": 1}'
    mock_cm = MagicMock()
    mock_cm.__enter__.return_value = mock_response
    mock_cm.__exit__.return_Value = False

    # 2) src 모듈의 urlopen을 patch
    with patch("src.urlopen") as mock_urlopen:
        mock_urlopen.side_effect = [
            HTTPError("http://x", 500, "err", {}, None),
            HTTPError("http://x", 500, "err", {}, None),
            mock_cm,
        ]

        status, body = client.get("/get", mode="retry")

    assert status == 200
    assert body == {"ok": 1}
    assert mock_urlopen.call_count == 3
