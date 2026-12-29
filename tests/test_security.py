"""Security checks (security checklist v3, docs/Security.md)."""

import pytest
import requests

from src import nass


def test_nass_errors_never_show_the_api_key(monkeypatch):
    """S35: a failed Quick Stats call must not repeat the address, which holds the key."""
    fake_key = "TESTKEY-not-a-real-key-1234567890"
    monkeypatch.setattr(nass.config, "api_key", lambda name: fake_key)

    def boom(url, params=None, timeout=None):
        raise requests.ConnectionError(f"Max retries exceeded with url: {url}?key={params['key']}")

    monkeypatch.setattr(nass.requests, "get", boom)
    with pytest.raises(RuntimeError) as err:
        nass.get("api_GET", {"commodity_desc": "CATTLE"})
    text = str(err.value) + repr(err.value.__cause__) + repr(err.value.__context__)
    assert fake_key not in text
    assert err.value.__context__ is None  # the original error (with the address) isn't kept
