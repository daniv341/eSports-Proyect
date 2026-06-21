from src.platform.domain.platform import Platform
from src.platform.infrastructure.repositories.platform_model import PlatformModel


class PlatformMapper:
    """Convierte entre la entidad de dominio y el modelo de persistencia."""

    @staticmethod
    def to_domain(model: PlatformModel) -> Platform:
        return Platform(
            id=model.id,
            console=model.console,
            status=model.status,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    @staticmethod
    def to_model(platform: Platform) -> PlatformModel:
        return PlatformModel(
            id=platform.id,
            console=platform.console,
            status=platform.status,
            created_at=platform.created_at,
            updated_at=platform.updated_at,
        )
