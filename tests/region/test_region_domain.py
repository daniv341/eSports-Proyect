import pytest
from datetime import datetime, timezone

from src.region.domain.region import Region, RegionStatus, RegionType
from src.region.domain.validate_region import Country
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

class TestCountry:
    def test_invalid_country_name(self):
        with pytest.raises(InvalidValueException):
            Country("A")
    
    def test_valid_country_name(self):
        country = Country("Argentina")
        assert country.value == "Argentina"

class TestRegionBehaviors:
    def test_active_region(self):
        status = RegionStatus.ACTIVE
        assert status.value == RegionStatus.ACTIVE

    def test_active_region(self):
        status = RegionStatus.INACTIVE
        assert status.value == RegionStatus.INACTIVE