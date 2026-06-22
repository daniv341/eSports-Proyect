from src.shared.config.security import revoke_token

class LogoutUserUseCase:
    async def execute(self, token: str) -> None:
        await revoke_token(token)