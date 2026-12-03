"""Probe reports the local IP it uses to reach the orchestrator."""

from __future__ import annotations

import ipaddress

from agent_mesh.edge.config_writer import get_local_ip


def test_returns_valid_ip_for_orchestrator():
    ip = get_local_ip("http://127.0.0.1:8000")
    assert ip is not None
    ipaddress.ip_address(ip)


def test_parser_handles_bare_host_and_https():
    # No scheme -> defaults to http; https defaults to 443. Both must resolve
    # a local address (UDP connect needs routing only, not a live peer).
    for url in ("127.0.0.1:8000", "https://127.0.0.1"):
        ip = get_local_ip(url)
        assert ip is not None, url
        ipaddress.ip_address(ip)


def test_empty_url_returns_none():
    assert get_local_ip("") is None
