from src.shared.exceptions.domain_exceptions import InvalidValueException

class Country:
    def __init__(self, value: str):
        value = value.strip()

        if not value or len(value) < 2:
            raise InvalidValueException("El country debe tener al menos 3 caracteres.")

        self.value = value

    def __str__(self):
        return self.value