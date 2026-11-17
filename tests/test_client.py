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
    client.search_event_frames("D1", "*-1d", "*", template_name="T")
    client.list_child_elements("E1")
    assert set(methods) == {"GET"}


def test_search_event_frames_sends_template_and_range():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        return httpx.Response(200, json={"Items": []})

    make_client(handler).search_event_frames("D1", "*-1d", "*", template_name="Batch")

    assert "/assetdatabases/D1/eventframes" in seen["url"]
    assert "templateName=Batch" in seen["url"]
    assert "nameFilter" not in seen["url"]


def test_search_attributes_sends_hierarchy_flag():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        return httpx.Response(200, json={"Items": []})

    make_client(handler).search_attributes("E1", "Temp*", search_full_hierarchy=True)

    assert "searchFullHierarchy=true" in seen["url"]


def test_bearer_mode_sends_token():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["auth"] = request.headers.get("authorization")
        return httpx.Response(200, json={"Items": []})

    client = PIClient(
        BASE,
        auth_mode="bearer",
        bearer_token="abc",
        transport=httpx.MockTransport(handler),
    )
    client.list_data_servers()
    assert seen["auth"] == "Bearer abc"


def test_anonymous_mode_sends_no_auth_header():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["auth"] = request.headers.get("authorization")
        return httpx.Response(200, json={"Items": []})

    PIClient(BASE, auth_mode="anonymous", transport=httpx.MockTransport(handler)).list_data_servers()
    assert seen["auth"] is None


def test_basic_mode_requires_credentials():
    with pytest.raises(PIConfigError):
        PIClient(BASE, auth_mode="basic")


def test_from_env_requires_url(monkeypatch):
    monkeypatch.delenv("PI_WEB_API_URL", raising=False)
    with pytest.raises(PIConfigError):
        PIClient.from_env()


def test_interpolated_at_times_repeats_time_param():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        return httpx.Response(200, json={"Items": []})

    make_client(handler).get_stream_interpolated_at_times("A1", ["*-1h", "*-2h"])

    assert "/streams/A1/interpolatedattimes" in seen["url"]
    assert seen["url"].count("time=") == 2


def test_summary_duration_only_sent_when_set():
    urls = []

    def handler(request: httpx.Request) -> httpx.Response:
        urls.append(str(request.url))
        return httpx.Response(200, json={"Items": []})

    c = make_client(handler)
    c.get_point_summary("P1", "*-1d", "*")
    c.get_point_summary("P1", "*-1d", "*", summary_duration="1h")

    assert "summaryDuration" not in urls[0]
    assert "summaryDuration=1h" in urls[1]


def test_ca_file_env_sets_verify(monkeypatch):
    monkeypatch.setenv("PI_WEB_API_URL", BASE)
    monkeypatch.setenv("PI_AUTH_MODE", "anonymous")
    monkeypatch.setenv("PI_CA_FILE", "/does/not/matter.pem")
    captured = {}

    import pi_system_mcp.client as mod

    real = mod.httpx.Client

    def fake(*args, **kwargs):
        captured["verify"] = kwargs["verify"]
        return real(transport=httpx.MockTransport(lambda r: httpx.Response(200)), base_url=BASE)

    monkeypatch.setattr(mod.httpx, "Client", fake)
    PIClient.from_env()

    assert captured["verify"] == "/does/not/matter.pem"


def test_max_count_is_capped():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        return httpx.Response(200, json={"Items": []})

    c = PIClient(BASE, auth_mode="anonymous", max_count=50, transport=httpx.MockTransport(handler))
    c.get_point_recorded("P1", "*-1d", "*", max_count=100000)

    assert "maxCount=50" in seen["url"]
