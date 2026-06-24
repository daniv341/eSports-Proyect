from src.shared.exceptions.domain_exceptions import InvalidValueException

class UserID:
    def __init__(self, value: str):
        value = value.strip()

        if len(value) == 0:
            raise InvalidValueException("El user_id no puede estar vacio, debe asociarse a un usuario.")

        self.value = value

    def __str__(self):
        return self.value

class Username:
    def __init__(self, value: str):
        value = value.strip()

        if len(value) < 3:
            raise InvalidValueException("El username debe tener al menos 3 caracteres.")
        if len(value) > 30:
            raise InvalidValueException("El username no puede superar 30 caracteres.")

        self.value = value

    def __str__(self):
        return self.value
    
class FullName:
    def __init__(self, value: str):
        value = value.strip()

        if len(value) < 2:
            raise InvalidValueException("El nombre completo debe tener al menos 2 caracteres.")
        if len(value) > 100:
            raise InvalidValueException("El nombre completo no puede superar 100 caracteres.")

        self.value = value

    def __str__(self):
        return self.value
    
class MainGame:
    def __init__(self, value: str):
        value = value.strip()

        if len(value) == 0:
            raise InvalidValueException("El juego principal no puede estar vacío.")

        self.value = value

    def __str__(self):
        return self.value