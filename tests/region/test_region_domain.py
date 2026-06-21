import pytest
from datetime import datetime, timezone

from src.region.domain.region import Region, RegionStatus, RegionType
from src.shared.exceptions.domain_exceptions import InvalidValueException

def make_region(**override) -> Region:
    defaults = dict(
        id="01R5T1234",
        country="Argentina",
        type=RegionType.SA,
        status=RegionStatus.ACTIVE,
    )
    defaults.update(override)
    return Region(**defaults)

class TestRegionCreation:
    def test_create_region_with_valid_data(self):
        region = make_region()
        assert region.country == "Argentina"
        assert region.type == RegionType.SA
        assert region.status == RegionStatus.ACTIVE


    def test_raises_if_country_too_short(self):
        with pytest.raises(InvalidValueException):
            make_region(country="A")

class TestRegionBehaviors:
    def test_inactive_changes_status(self):
        region = make_region()
        region.inactive()
        assert region.status == RegionStatus.INACTIVE