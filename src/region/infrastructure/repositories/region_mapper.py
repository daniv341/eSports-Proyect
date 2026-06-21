from src.region.domain.region import Region
from src.region.infrastructure.repositories.region_model import RegionModel

class RegionMapper:
    """
    se encarga de traducir entre la entidad de dominio y el modelo de bd
    """

    @staticmethod
    def to_domain(model: RegionModel) -> Region:
        return Region(
            id=model.id,
            country=model.country,
            type=model.type,
            status=model.status,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    @staticmethod
    def to_model(region: Region) -> RegionModel:
        return RegionModel(
            id=region.id,
            country=region.country,
            type=region.type,
            status=region.status,
            created_at=region.created_at,
            updated_at=region.updated_at,
        )