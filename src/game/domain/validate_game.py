from src.shared.exceptions.domain_exceptions import InvalidValueException

class Title:
    def __init__(self, value: str):
        value = value.strip()

        if len(value) < 2:
            raise InvalidValueException("El title debe tener al menos 2 caracteres.")
        if len(value) > 50:
            raise InvalidValueException("El title no puede superar 50 caracteres.")

        self.value = value

    def __str__(self):
        return self.value
    
class Publisher:
    def __init__(self, value: str):
        value = value.strip()

        if len(value) < 2:
            raise InvalidValueException("El publisher debe tener al menos 2 caracteres.")
        if len(value) > 50:
            raise InvalidValueException("El publisher no puede superar 30 caracteres.")

        self.value = value

    def __str__(self):
        return self.value