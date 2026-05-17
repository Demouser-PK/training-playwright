"""Shared pytest hooks for Day 11 training."""

import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run browser tests in headed mode where supported.",
    )


@pytest.fixture
def headless(request):
    """Return False when --headed is passed on CLI."""
    return not request.config.getoption("--headed")
