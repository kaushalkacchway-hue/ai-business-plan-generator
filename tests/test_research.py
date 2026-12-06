from research import research_competitor


def test_invalid_url_is_reported():
    result = research_competitor("file:///etc/passwd")
    assert result.status == "error"
    assert result.error


def test_missing_scheme_is_reported():
    result = research_competitor("example.com")
    assert result.status == "error"
