class LoyaltyService:
    async def get_discount(self, passport: str) -> float:
        raise NotImplementedError("Внешний сервис недоступен")
