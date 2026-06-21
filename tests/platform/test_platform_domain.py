import pytest
from datetime import datetime, timezone

from src.platform.domain.platform import Platform, Console, PlatformStatus
from src.shared.exceptions.domain_exceptions import InvalidValueException


def make_platform(**overrides) -> Platform:
    """Factory con valores válidos por defecto para tests."""
    defaults = dict(
        id="01JTEST00001",
        console=Console.PC,
        status=PlatformStatus.ACTIVE,
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )
    defaults.update(overrides)
    return Platform(**defaults)


class TestCreatePlatform:
    def test_create_valid(self):
        platform = make_platform()
        assert platform.console == Console.PC
        assert platform.status == PlatformStatus.ACTIVE


class TestPlatformBehaviors:
    def test_activate(self):
        platform = make_platform(status=PlatformStatus.INACTIVE)
        platform.activate()
        assert platform.status == PlatformStatus.ACTIVE

    def test_deactivate(self):
        platform = make_platform()
        platform.deactivate()
        assert platform.status == PlatformStatus.INACTIVE
