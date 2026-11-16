import httpx
import pytest

from pi_system_mcp.client import PIClient, PIConfigError

BASE = "https://pi.example.com/piwebapi"


def make_client(handler):
    return PIClient(BASE, username="u", password="p", transport=httpx.MockTransport(handler))


def test_search_points_passes_filter_and_returns_items():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        seen["auth"] = request.headers.get("authorization")
        return httpx.Response(200, json={"Items": [{"Name": "SINUSOID", "WebId": "P1"}]})

    items = make_client(handler).search_points("SIN*", "DS1", max_count=5)

    assert items == [{"Name": "SINUSOID", "WebId": "P1"}]
    assert "/dataservers/DS1/points" in seen["url"]
    assert "maxCount=5" in seen["url"]
    assert seen["auth"].startswith("Basic ")


def test_get_point_recorded_sends_time_range():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        return httpx.Response(200, json={"Items": []})

    make_client(handler).get_point_recorded("P1", "*-1d", "*")

    assert "/points/P1/recorded" in seen["url"]
    assert "startTime=" in seen["url"] and "endTime=" in seen["url"]


def test_http_errors_raise():
    client = make_client(lambda r: httpx.Response(401, json={"Errors": ["denied"]}))
    with pytest.raises(httpx.HTTPStatusError):
        client.list_data_servers()


def test_client_only_issues_get_requests():
    methods = []

    def handler(request: httpx.Request) -> httpx.Response:
        methods.append(request.method)
        return httpx.Response(200, json={"Items": []})

    client = make_client(handler)
    client.list_data_servers()
    client.list_asset_servers()
    client.get_point_value("P1")
    client.get_element_attributes("E1")
    assert set(methods) == {"GET"}


def test_from_env_requires_url(monkeypatch):
    monkeypatch.delenv("PI_WEB_API_URL", raising=False)
    with pytest.raises(PIConfigError):
        PIClient.from_env()
