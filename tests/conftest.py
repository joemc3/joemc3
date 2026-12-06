"""Shared test fixtures for Folio."""

import pytest
from pathlib import Path

FIXTURES_DIR = Path(__file__).parent / "fixtures"


@pytest.fixture
def fixtures_dir():
    return FIXTURES_DIR


@pytest.fixture
def tmp_config(tmp_path):
    """Write a valid .profile.yml to a temp directory and return its path."""
    config_text = (FIXTURES_DIR / "sample_config.yml").read_text()
    config_path = tmp_path / ".profile.yml"
    config_path.write_text(config_text)
    return config_path


@pytest.fixture(autouse=True)
def _run_in_tmp_cwd(tmp_path_factory, monkeypatch):
    """Run every test from a scratch directory so `generate` never writes into the checkout."""
    monkeypatch.chdir(tmp_path_factory.mktemp("cwd"))
