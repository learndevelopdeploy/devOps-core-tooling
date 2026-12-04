from dashboard import get_user_dashboard


def test_get_user_dashboard():
    result = get_user_dashboard("Developer")

    assert result["user"] == "Developer"
    assert result["application"] == "DevOps Core Tooling"
    assert result["status"] == "Running"
