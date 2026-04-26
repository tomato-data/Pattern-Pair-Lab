from src import (
    FakeTransport,
    Response,
    HttpClient,
    BasicHttpStrategy,
    RetryableHttpStrategy,
)


def test_basic_strategy():
    transport = FakeTransport([Response(200, {"data": "ok"})])
    client: HttpClient = BasicHttpStrategy(transport)
    response = client.get("/api/users")

    assert response.status == 200
    assert response.body == {"data": "ok"}
    assert len(transport.calls) == 1


def test_retry_eventually_succeeds():
    transport = FakeTransport(
        [
            Response(500, {}),
            Response(500, {}),
            Response(200, {"ok": "1"}),
        ]
    )
    client: HttpClient = RetryableHttpStrategy(transport, max_retries=3)
    response = client.get("/api/users")

    assert response.status == 200
    assert len(transport.calls) == 3
