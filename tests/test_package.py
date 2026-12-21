"""Smoke test: the package installs and can be imported."""

import industry_eye


def test_package_has_version() -> None:
    assert industry_eye.__version__ == "0.1.0"
