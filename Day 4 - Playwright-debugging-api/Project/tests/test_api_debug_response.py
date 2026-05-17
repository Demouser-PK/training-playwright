"""Lab 15: Print API debug information."""

from playwright.sync_api import sync_playwright


def test_debug_api_response(capsys):
    with sync_playwright() as p:
        request_context = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com"
        )
        response = request_context.get("/posts/1")
        print("Status Code:", response.status)
        print("Response Body:", response.text())
        assert response.status == 200
        request_context.dispose()
    captured = capsys.readouterr()
    assert "Status Code: 200" in captured.out
